"""M34 Loyalty — streak.

Purpose
-------
Tracks consecutive-day purchase activity per customer to power streak bonuses
and re-engagement nudges.

Boundary
--------
* Streak tracking only. Earning math lives in loyalty_calculator.

Code → tests/modules/m34_loyalty/test_streak.py · 🔒 locked (M34).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional, Set

_ONE_DAY = dt.timedelta(days=1)


class Streak:
    """Consecutive activity days for one customer."""

    def __init__(self, customer_id: str) -> None:
        if not customer_id.strip():
            raise ValueError("ST-0001: customer_id cannot be empty")
        self.customer_id = customer_id.strip()
        self._dates: Set[dt.date] = set()

    def record_activity(self, on: Optional[dt.date] = None) -> None:
        self._dates.add(on or dt.date.today())

    def has_activity(self, on: dt.date) -> bool:
        return on in self._dates

    def current_streak(self, on: Optional[dt.date] = None) -> int:
        end = on or dt.date.today()
        if end not in self._dates:
            end -= _ONE_DAY
        count = 0
        while end in self._dates:
            count += 1
            end -= _ONE_DAY
        return count

    def best_streak(self) -> int:
        best = 0
        current = 0
        previous: Optional[dt.date] = None
        for day in sorted(self._dates):
            if previous is not None and (day - previous).days == 1:
                current += 1
            else:
                current = 1
            best = max(best, current)
            previous = day
        return best

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "current_streak": self.current_streak(),
            "best_streak": self.best_streak(),
            "active_dates": sorted(d.isoformat() for d in self._dates),
        }

    def __len__(self) -> int:
        return len(self._dates)
