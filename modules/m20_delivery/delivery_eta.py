"""M20 Delivery & Pickup — delivery_eta.

Purpose
-------
Estimated arrival time and lateness checks.

Boundary
--------
* ETA arithmetic.

Code → tests/modules/m20_delivery/test_delivery_eta.py · 🔒 locked (M20).
"""

from __future__ import annotations

import datetime as dt
from typing import Optional


class DeliveryEta:
    def __init__(self, delivery_id: str, *, estimated_minutes: int = 0) -> None:
        if not delivery_id.strip():
            raise ValueError("ETA-0001: delivery_id cannot be empty")
        if estimated_minutes < 0:
            raise ValueError("ETA-0002: estimated_minutes must be >= 0")
        self.delivery_id = delivery_id.strip()
        self.estimated_minutes = estimated_minutes

    def arrival_time(self, start: Optional[dt.datetime] = None) -> dt.datetime:
        base = start or dt.datetime.now()
        return base + dt.timedelta(minutes=self.estimated_minutes)

    def is_late(self, actual_minutes: int) -> bool:
        return actual_minutes > self.estimated_minutes

    def delay_minutes(self, actual_minutes: int) -> int:
        return max(0, actual_minutes - self.estimated_minutes)
