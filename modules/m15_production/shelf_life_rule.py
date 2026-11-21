"""M15 Production & Processing — shelf_life_rule.

Purpose
-------
Shelf-life rule: expiry date derived from production date + shelf days.

Boundary
--------
* Shelf-life data + date arithmetic.

Code → tests/modules/m15_production/test_shelf_life_rule.py · 🔒 locked (M15).
"""

from __future__ import annotations

import datetime as dt
from typing import Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: DateLike) -> dt.date:
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class ShelfLifeRule:
    def __init__(self, product_id: str, shelf_life_days: int) -> None:
        if not product_id.strip():
            raise ValueError("SLR-0001: product_id cannot be empty")
        if shelf_life_days < 0:
            raise ValueError("SLR-0002: shelf_life_days must be >= 0")
        self.product_id = product_id.strip()
        self.shelf_life_days = shelf_life_days

    def expiry_date(self, produced_date: DateLike) -> dt.date:
        return _coerce_date(produced_date) + dt.timedelta(days=self.shelf_life_days)

    def days_remaining(self, produced_date: DateLike, now: Optional[DateLike] = None) -> int:
        today = _coerce_date(now) if now is not None else dt.date.today()
        return (self.expiry_date(produced_date) - today).days
