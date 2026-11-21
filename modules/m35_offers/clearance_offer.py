"""M35 Offers — clearance_offer.

Purpose
-------
A clearance offer derived from a clearance_rule: discounts a product when the
rule matches (aged stock / near expiry / overstock).

Boundary
--------
* Clearance discount math only.

Code → tests/modules/m35_offers/test_clearance_offer.py · 🔒 locked (M35).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine
from modules.m35_offers.clearance_rule import ClearanceRule


class ClearanceOffer:
    """A rule-gated clearance discount for one product."""

    def __init__(
        self,
        product: str,
        business_line: str,
        discount_percent: object,
        *,
        rule: Optional[ClearanceRule] = None,
        reason: str = "",
    ) -> None:
        if not product.strip():
            raise ValueError("CO-0001: product cannot be empty")
        try:
            percent = Decimal(str(discount_percent))
        except InvalidOperation as exc:
            raise ValueError(f"CO-0002: invalid discount_percent {discount_percent!r}") from exc
        if not 0 <= percent <= 100:
            raise ValueError("CO-0003: discount_percent must be between 0 and 100")
        self.product = product.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.discount_percent = percent
        self.rule = rule
        self.reason = reason

    def applies(
        self,
        *,
        stock_age_days: Optional[int] = None,
        expiry_days: Optional[int] = None,
        quantity: Optional[object] = None,
    ) -> bool:
        if self.rule is None:
            return True
        return self.rule.evaluate(
            stock_age_days=stock_age_days,
            expiry_days=expiry_days,
            quantity=quantity,
        )

    def discount_for(self, amount: object) -> Decimal:
        try:
            base = Decimal(str(amount))
        except InvalidOperation as exc:
            raise ValueError(f"CO-0004: invalid amount {amount!r}") from exc
        return (base * self.discount_percent / Decimal("100")).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product": self.product,
            "business_line": self.business_line,
            "discount_percent": str(self.discount_percent),
            "reason": self.reason,
            "rule": self.rule.name if self.rule else None,
        }
