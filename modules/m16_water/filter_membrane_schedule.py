"""M16 Water Operations — filter_membrane_schedule.

Purpose
-------
Filter/membrane replacement schedule with due-date checks.

Boundary
--------
* Schedule data + date arithmetic.

Code → tests/modules/m16_water/test_filter_membrane_schedule.py · 🔒 locked (M16).
"""

from __future__ import annotations

import datetime as dt
from typing import Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: DateLike) -> dt.date:
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class FilterMembraneSchedule:
    def __init__(self, filter_id: str, *, installed_date: DateLike, replacement_interval_days: int) -> None:
        if not filter_id.strip():
            raise ValueError("FMS-0001: filter_id cannot be empty")
        if replacement_interval_days < 1:
            raise ValueError("FMS-0002: interval must be >= 1")
        self.filter_id = filter_id.strip()
        self.installed_date = _coerce_date(installed_date)
        self.replacement_interval_days = replacement_interval_days

    def next_due_date(self) -> dt.date:
        return self.installed_date + dt.timedelta(days=self.replacement_interval_days)

    def days_until_due(self, now: Optional[DateLike] = None) -> int:
        today = _coerce_date(now) if now is not None else dt.date.today()
        return (self.next_due_date() - today).days

    def is_due(self, now: Optional[DateLike] = None) -> bool:
        return self.days_until_due(now) <= 0
