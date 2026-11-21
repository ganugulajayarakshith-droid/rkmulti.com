"""M35 Offers — offer.

Purpose
-------
A single promotion offer: percentage or flat discount, optionally scoped to a
product, business line, minimum quantity, and validity window.

Boundary
--------
* Offer data + applicability + discount math only.

Code → tests/modules/m35_offers/test_offer.py · 🔒 locked (M35).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine

_OFFER_TYPES = {"percentage", "flat"}


class Offer:
    """A discount offer."""

    def __init__(
        self,
        name: str,
        offer_type: str,
        value: object,
        *,
        business_line: Optional[str] = None,
        product: Optional[str] = None,
        min_quantity: Optional[object] = None,
        valid_from: Optional[dt.date] = None,
        valid_to: Optional[dt.date] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("OF-0001: name cannot be empty")
        if offer_type not in _OFFER_TYPES:
            raise ValueError(f"OF-0002: invalid offer_type {offer_type!r}")
        try:
            amount = Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"OF-0003: invalid value {value!r}") from exc
        if amount < 0:
            raise ValueError("OF-0004: value cannot be negative")
        self.name = name.strip()
        self.offer_type = offer_type
        self.value = amount
        self.business_line = BusinessLine.parse(business_line).value if business_line else None
        self.product = product.strip() if product else None
        self.min_quantity = Decimal(str(min_quantity)) if min_quantity is not None else None
        self.valid_from = valid_from
        self.valid_to = valid_to

    def applies_to(
        self,
        *,
        product: Optional[str] = None,
        business_line: Optional[str] = None,
        quantity: Optional[object] = None,
        on: Optional[dt.date] = None,
    ) -> bool:
        if self.valid_from and on and on < self.valid_from:
            return False
        if self.valid_to and on and on > self.valid_to:
            return False
        if self.business_line and business_line != self.business_line:
            return False
        if self.product and product != self.product:
            return False
        if self.min_quantity is not None and quantity is not None:
            if Decimal(str(quantity)) < self.min_quantity:
                return False
        return True

    def discount_for(self, amount: object) -> Decimal:
        try:
            base = Decimal(str(amount))
        except InvalidOperation as exc:
            raise ValueError(f"OF-0005: invalid amount {amount!r}") from exc
        if self.offer_type == "percentage":
            discount = (base * self.value / Decimal("100")).quantize(Decimal("0.01"))
        else:
            discount = min(self.value, base).quantize(Decimal("0.01"))
        return max(discount, Decimal("0"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "offer_type": self.offer_type,
            "value": str(self.value),
            "business_line": self.business_line,
            "product": self.product,
            "min_quantity": str(self.min_quantity) if self.min_quantity is not None else None,
            "valid_from": self.valid_from.isoformat() if self.valid_from else None,
            "valid_to": self.valid_to.isoformat() if self.valid_to else None,
        }
