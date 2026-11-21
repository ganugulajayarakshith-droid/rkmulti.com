"""M37 Subscription — subscription_schedule.

Purpose
-------
Computes upcoming delivery dates for a subscription frequency.

Boundary
--------
* Schedule math only.

Code → tests/modules/m37_subscription/test_subscription_schedule.py · 🔒 locked (M37).
"""

from __future__ import annotations

import datetime as dt
from typing import List

_INTERVALS = {"daily": 1, "weekly": 7, "biweekly": 14, "monthly": 30}


class SubscriptionSchedule:
    """Generates next delivery dates for a frequency."""

    def __init__(self, frequency: str) -> None:
        if frequency not in _INTERVALS:
            raise ValueError(f"SCH-0001: invalid frequency {frequency!r}")
        self.frequency = frequency

    @property
    def interval_days(self) -> int:
        return _INTERVALS[self.frequency]

    def next_dates(self, from_date: dt.date, count: int) -> List[dt.date]:
        if count < 0:
            raise ValueError("SCH-0002: count cannot be negative")
        return [
            from_date + dt.timedelta(days=self.interval_days * (i + 1))
            for i in range(count)
        ]
