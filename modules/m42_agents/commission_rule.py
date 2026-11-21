"""M42 Agents — commission_rule.

Purpose
-------
A commission rule (percentage or flat), optionally scoped to a business line
and a minimum sales amount.

Boundary
--------
* Rule data + commission math only.

Code → tests/modules/m42_agents/test_commission_rule.py · 🔒 locked (M42).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine

_RULE_TYPES = {"percentage", "flat"}


class CommissionRule:
    """A commission rule."""

    def __init__(
        self,
        name: str,
        rule_type: str,
        value: object,
        *,
        business_line: Optional[str] = None,
        min_sales: object = "0",
    ) -> None:
        if not name.strip():
            raise ValueError("CMR-0001: name cannot be empty")
        if rule_type not in _RULE_TYPES:
            raise ValueError(f"CMR-0002: invalid rule_type {rule_type!r}")
        value_dec = self._dec(value)
        min_dec = self._dec(min_sales)
        if value_dec < 0 or min_dec < 0:
            raise ValueError("CMR-0003: value/min_sales cannot be negative")
        self.name = name.strip()
        self.rule_type = rule_type
        self.value = value_dec
        self.business_line = BusinessLine.parse(business_line).value if business_line else None
        self.min_sales = min_dec

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CMR-0004: invalid decimal {value!r}") from exc

    def applies_to(self, business_line: str, sales_amount: object) -> bool:
        if self.business_line and business_line != self.business_line:
            return False
        return self._dec(sales_amount) >= self.min_sales

    def commission_for(self, sales_amount: object) -> Decimal:
        amount = self._dec(sales_amount)
        if self.rule_type == "percentage":
            return (amount * self.value / Decimal("100")).quantize(Decimal("0.01"))
        return min(self.value, amount).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "rule_type": self.rule_type,
            "value": str(self.value),
            "business_line": self.business_line,
            "min_sales": str(self.min_sales),
        }
