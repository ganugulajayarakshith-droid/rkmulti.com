"""M35 Offers — offer_rule.

Purpose
-------
Condition rules that gate an offer (minimum spend, minimum quantity, business
line, customer segment, validity window). offer_engine evaluates them.

Boundary
--------
* Rule data + evaluation only.

Code → tests/modules/m35_offers/test_offer_rule.py · 🔒 locked (M35).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class OfferRule:
    """A named condition that must pass for an offer to apply."""

    def __init__(
        self,
        name: str,
        *,
        offer_name: Optional[str] = None,
        min_spend: Optional[object] = None,
        min_quantity: Optional[object] = None,
        business_lines: Optional[List[str]] = None,
        customer_segments: Optional[List[str]] = None,
        valid_from: Optional[dt.date] = None,
        valid_to: Optional[dt.date] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("OR-0001: name cannot be empty")
        self.name = name.strip()
        self.offer_name = offer_name
        self.min_spend = self._dec(min_spend) if min_spend is not None else None
        self.min_quantity = self._dec(min_quantity) if min_quantity is not None else None
        self.business_lines = list(business_lines) if business_lines else None
        self.customer_segments = list(customer_segments) if customer_segments else None
        self.valid_from = valid_from
        self.valid_to = valid_to

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"OR-0002: invalid decimal {value!r}") from exc

    def evaluate(
        self,
        *,
        spend: Optional[object] = None,
        quantity: Optional[object] = None,
        business_line: Optional[str] = None,
        customer_segment: Optional[str] = None,
        on: Optional[dt.date] = None,
    ) -> bool:
        if self.valid_from and on and on < self.valid_from:
            return False
        if self.valid_to and on and on > self.valid_to:
            return False
        if self.min_spend is not None and (spend is None or self._dec(spend) < self.min_spend):
            return False
        if self.min_quantity is not None and (quantity is None or self._dec(quantity) < self.min_quantity):
            return False
        if self.business_lines and business_line not in self.business_lines:
            return False
        if self.customer_segments and customer_segment not in self.customer_segments:
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "offer_name": self.offer_name,
            "min_spend": str(self.min_spend) if self.min_spend is not None else None,
            "min_quantity": str(self.min_quantity) if self.min_quantity is not None else None,
            "business_lines": self.business_lines,
            "customer_segments": self.customer_segments,
            "valid_from": self.valid_from.isoformat() if self.valid_from else None,
            "valid_to": self.valid_to.isoformat() if self.valid_to else None,
        }
