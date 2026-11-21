"""M05 Product Catalog — product_price.

Purpose
-------
Reference price for a product with effective dates. Actual price
resolution/calculation lives in M07.

Boundary
--------
* Data/reference only. Money uses Decimal.

Code → tests/modules/m05_catalog/test_product_price.py · 🔒 locked (M05).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    if isinstance(value, dt.date):
        return value
    return dt.date.fromisoformat(value)


class ProductPrice:
    def __init__(
        self,
        product_id: str,
        price: object,
        *,
        currency: str = "INR",
        effective_from: Optional[DateLike] = None,
        effective_to: Optional[DateLike] = None,
    ) -> None:
        if not product_id.strip():
            raise ValueError("PRICE-0001: product_id cannot be empty")
        price = Decimal(str(price))
        if price < 0:
            raise ValueError("PRICE-0002: price cannot be negative")
        self.product_id = product_id.strip()
        self.price = price
        self.currency = currency.strip().upper()
        self.effective_from = _coerce_date(effective_from)
        self.effective_to = _coerce_date(effective_to)

    def is_effective(self, on: Optional[DateLike] = None) -> bool:
        today = _coerce_date(on) or dt.date.today()
        if self.effective_from and today < self.effective_from:
            return False
        if self.effective_to and today > self.effective_to:
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product_id": self.product_id,
            "price": str(self.price),
            "currency": self.currency,
            "effective_from": self.effective_from.isoformat() if self.effective_from else None,
            "effective_to": self.effective_to.isoformat() if self.effective_to else None,
        }
