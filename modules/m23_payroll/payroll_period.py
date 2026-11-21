"""M23 Payroll — payroll_period.

Purpose
-------
A payroll period (start/end dates).

Boundary
--------
* Period data + date arithmetic.

Code → tests/modules/m23_payroll/test_payroll_period.py · 🔒 locked (M23).
"""

from __future__ import annotations

import datetime as dt
from typing import Union

DateLike = Union[dt.date, str]


def _coerce_date(value: DateLike) -> dt.date:
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class PayrollPeriod:
    def __init__(self, period_id: str, *, start_date: DateLike, end_date: DateLike) -> None:
        if not period_id.strip():
            raise ValueError("PP-0001: period_id cannot be empty")
        start = _coerce_date(start_date)
        end = _coerce_date(end_date)
        if end < start:
            raise ValueError("PP-0002: end_date before start_date")
        self.period_id = period_id.strip()
        self.start_date = start
        self.end_date = end

    def duration_days(self) -> int:
        return (self.end_date - self.start_date).days + 1

    def contains(self, date: DateLike) -> bool:
        d = _coerce_date(date)
        return self.start_date <= d <= self.end_date
