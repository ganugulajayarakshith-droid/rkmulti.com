"""M35 Offers — offer_engine.

Purpose
-------
Applies offers (gated by rules) to a basket line and returns the applied
offers plus the final payable amount.

Boundary
--------
* Application orchestration only. Offer/rule data lives in their own files.

Code → tests/modules/m35_offers/test_offer_engine.py · 🔒 locked (M35).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional, Tuple

from modules.m35_offers.offer import Offer
from modules.m35_offers.offer_rule import OfferRule

_ZERO = Decimal("0")


class AppliedOffer:
    """An offer applied to a line with its discount."""

    def __init__(self, offer: Offer, discount: Decimal, reason: str = "") -> None:
        self.offer = offer
        self.discount = discount
        self.reason = reason

    def to_dict(self) -> Dict[str, Any]:
        return {"offer": self.offer.name, "discount": str(self.discount), "reason": self.reason}


class OfferEngine:
    """Evaluates and applies offers to a line item."""

    def __init__(
        self,
        offers: Optional[List[Offer]] = None,
        rules: Optional[List[OfferRule]] = None,
    ) -> None:
        self._offers = list(offers or [])
        self._rules = list(rules or [])

    def add_offer(self, offer: Offer) -> None:
        self._offers.append(offer)

    def add_rule(self, rule: OfferRule) -> None:
        self._rules.append(rule)

    def rules_for(self, offer_name: str) -> List[OfferRule]:
        return [r for r in self._rules if r.offer_name == offer_name]

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"OE-0001: invalid decimal {value!r}") from exc

    def _rules_pass(
        self,
        offer_name: str,
        *,
        spend: Decimal,
        quantity: object,
        business_line: str,
        customer_segment: Optional[str],
        on: Optional[dt.date],
    ) -> bool:
        return all(
            rule.evaluate(
                spend=spend,
                quantity=quantity,
                business_line=business_line,
                customer_segment=customer_segment,
                on=on,
            )
            for rule in self.rules_for(offer_name)
        )

    def apply_line(
        self,
        product: str,
        business_line: str,
        quantity: object,
        unit_price: object,
        *,
        customer_segment: Optional[str] = None,
        on: Optional[dt.date] = None,
    ) -> Tuple[List[AppliedOffer], Decimal]:
        qty = self._dec(quantity)
        price = self._dec(unit_price)
        gross = (qty * price).quantize(Decimal("0.01"))
        applied: List[AppliedOffer] = []
        total_discount = _ZERO
        for offer in self._offers:
            if not offer.applies_to(product=product, business_line=business_line, quantity=qty, on=on):
                continue
            if not self._rules_pass(
                offer.name,
                spend=gross,
                quantity=qty,
                business_line=business_line,
                customer_segment=customer_segment,
                on=on,
            ):
                continue
            discount = offer.discount_for(gross)
            if discount <= 0:
                continue
            applied.append(AppliedOffer(offer, discount))
            total_discount += discount
        final = max(gross - total_discount, _ZERO).quantize(Decimal("0.01"))
        return applied, final
