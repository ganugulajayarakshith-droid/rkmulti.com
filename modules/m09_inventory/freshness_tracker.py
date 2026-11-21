"""M09 Inventory — freshness_tracker.

Purpose
-------
Tracks when produce was received and its age/freshness.

Boundary
--------
* Freshness data. Age in whole days.

Code → tests/modules/m09_inventory/test_freshness_tracker.py · 🔒 locked (M09).
"""

from __future__ import annotations

import datetime as dt
from typing import Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: DateLike) -> dt.date:
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class FreshnessTracker:
    def __init__(self) -> None:
        self._received: Dict[str, dt.date] = {}

    def record_received(self, product_id: str, date: DateLike) -> None:
        self._received[product_id] = _coerce_date(date)

    def received_date(self, product_id: str) -> Optional[dt.date]:
        return self._received.get(product_id)

    def age_days(self, product_id: str, now: Optional[DateLike] = None) -> Optional[int]:
        received = self._received.get(product_id)
        if received is None:
            return None
        today = _coerce_date(now) if now is not None else dt.date.today()
        return (today - received).days

    def is_fresh(self, product_id: str, max_days: int, now: Optional[DateLike] = None) -> bool:
        age = self.age_days(product_id, now)
        if age is None:
            return False
        return age <= max_days

    def __len__(self) -> int:
        return len(self._received)
