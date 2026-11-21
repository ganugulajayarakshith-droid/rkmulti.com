"""M09 Inventory — stock_batch.

Purpose
-------
A stock batch with received/expiry dates and cost, supporting deduction
and expiry checks (FIFO source).

Boundary
--------
* Stock data. Quantity/cost use Decimal.

Code → tests/modules/m09_inventory/test_stock_batch.py · 🔒 locked (M09).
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


class StockBatch:
    def __init__(
        self,
        batch_id: str,
        product_id: str,
        quantity: object,
        *,
        received_date: Optional[DateLike] = None,
        expiry_date: Optional[DateLike] = None,
        cost_price: Optional[object] = None,
    ) -> None:
        if not batch_id.strip():
            raise ValueError("BATCH-0001: batch_id cannot be empty")
        if not product_id.strip():
            raise ValueError("BATCH-0002: product_id cannot be empty")
        qty = Decimal(str(quantity))
        if qty < 0:
            raise ValueError("BATCH-0003: quantity must be >= 0")
        self.batch_id = batch_id.strip()
        self.product_id = product_id.strip()
        self.quantity = qty
        self.received_date = _coerce_date(received_date)
        self.expiry_date = _coerce_date(expiry_date)
        self.cost_price = Decimal(str(cost_price)) if cost_price is not None else None

    def deduct(self, quantity: object) -> Decimal:
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("BATCH-0004: quantity must be >= 0")
        if value > self.quantity:
            raise ValueError("BATCH-0005: insufficient batch quantity")
        self.quantity -= value
        return self.quantity

    def is_expired(self, now: Optional[DateLike] = None) -> bool:
        if self.expiry_date is None:
            return False
        today = _coerce_date(now) or dt.date.today()
        return today >= self.expiry_date

    def days_to_expiry(self, now: Optional[DateLike] = None) -> Optional[int]:
        if self.expiry_date is None:
            return None
        today = _coerce_date(now) or dt.date.today()
        return (self.expiry_date - today).days

    def to_dict(self) -> Dict[str, Any]:
        return {
            "batch_id": self.batch_id,
            "product_id": self.product_id,
            "quantity": str(self.quantity),
            "expiry_date": self.expiry_date.isoformat() if self.expiry_date else None,
        }
