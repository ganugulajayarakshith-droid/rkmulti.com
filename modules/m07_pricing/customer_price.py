"""M07 Pricing Engine — customer_price.

Purpose
-------
Customer-specific unit price (per customer per product).

Boundary
--------
* Pricing data + lookup. Money uses Decimal.

Code → tests/modules/m07_pricing/test_customer_price.py · 🔒 locked (M07).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class CustomerPrice:
    def __init__(
        self,
        customer_id: str,
        product_id: str,
        price: object,
        *,
        effective_from: Optional[DateLike] = None,
        effective_to: Optional[DateLike] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("CPRICE-0001: customer_id cannot be empty")
        if not product_id.strip():
            raise ValueError("CPRICE-0002: product_id cannot be empty")
        value = Decimal(str(price))
        if value < 0:
            raise ValueError("CPRICE-0003: price cannot be negative")
        self.customer_id = customer_id.strip()
        self.product_id = product_id.strip()
        self.price = value
        self.effective_from = _coerce_date(effective_from)
        self.effective_to = _coerce_date(effective_to)

    def applies_on(self, on: Optional[DateLike] = None) -> bool:
        today = _coerce_date(on) or dt.date.today()
        if self.effective_from and today < self.effective_from:
            return False
        if self.effective_to and today > self.effective_to:
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "product_id": self.product_id,
            "price": str(self.price),
            "effective_from": self.effective_from.isoformat() if self.effective_from else None,
            "effective_to": self.effective_to.isoformat() if self.effective_to else None,
        }
