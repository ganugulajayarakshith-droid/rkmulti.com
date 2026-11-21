"""M42 Agents — commission_calculator.

Purpose
-------
Calculates total commission for a sale by applying all matching commission
rules.

Boundary
--------
* Aggregation of rule results only.

Code → tests/modules/m42_agents/test_commission_calculator.py · 🔒 locked (M42).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m42_agents.commission_rule import CommissionRule

_ZERO = Decimal("0")


class CommissionCalculator:
    """Applies commission rules to sales."""

    def __init__(self, rules: Optional[List[CommissionRule]] = None) -> None:
        self._rules = list(rules or [])

    def add_rule(self, rule: CommissionRule) -> None:
        if not isinstance(rule, CommissionRule):
            raise TypeError("CMC-0001: expected CommissionRule")
        self._rules.append(rule)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CMC-0002: invalid decimal {value!r}") from exc

    def calculate(self, business_line: str, sales_amount: object) -> Decimal:
        amount = self._dec(sales_amount)
        total = _ZERO
        for rule in self._rules:
            if rule.applies_to(business_line, amount):
                total += rule.commission_for(amount)
        return total.quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {"rules": [r.to_dict() for r in self._rules]}

    def __len__(self) -> int:
        return len(self._rules)
