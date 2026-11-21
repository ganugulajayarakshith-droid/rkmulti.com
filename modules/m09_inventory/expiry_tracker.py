"""M09 Inventory — expiry_tracker.

Purpose
-------
Tracks batches and surfaces expired / expiring-soon batches.

Boundary
--------
* Expiry data + queries.

Code → tests/modules/m09_inventory/test_expiry_tracker.py · 🔒 locked (M09).
"""

from __future__ import annotations

import datetime as dt
from typing import List, Optional, Union

from modules.m09_inventory.stock_batch import StockBatch

DateLike = Union[dt.date, str]


class ExpiryTracker:
    def __init__(self) -> None:
        self._batches: List[StockBatch] = []

    def add_batch(self, batch: StockBatch) -> None:
        self._batches.append(batch)

    def expired(self, now: Optional[DateLike] = None) -> List[StockBatch]:
        return [b for b in self._batches if b.is_expired(now)]

    def expiring_soon(self, days: int, now: Optional[DateLike] = None) -> List[StockBatch]:
        out = []
        for batch in self._batches:
            remaining = batch.days_to_expiry(now)
            if remaining is not None and 0 <= remaining <= days:
                out.append(batch)
        return out

    def batches_for(self, product_id: str) -> List[StockBatch]:
        return [b for b in self._batches if b.product_id == product_id]

    def __len__(self) -> int:
        return len(self._batches)
