"""M22 Worker / Staff — attendance.

Purpose
-------
Tracks daily attendance and hours.

Boundary
--------
* Attendance data.

Code → tests/modules/m22_worker/test_attendance.py · 🔒 locked (M22).
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal
from typing import List, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: DateLike) -> dt.date:
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


@dataclass
class AttendanceRecord:
    employee_id: str
    date: dt.date
    status: str  # "present" | "absent" | "half_day"
    hours: Decimal


class Attendance:
    def __init__(self) -> None:
        self.records: List[AttendanceRecord] = []

    def mark(self, employee_id: str, date: DateLike, *, status: str = "present", hours: object = Decimal("0")) -> AttendanceRecord:
        if status not in ("present", "absent", "half_day"):
            raise ValueError("ATT-0001: invalid status")
        value = Decimal(str(hours))
        if value < 0:
            raise ValueError("ATT-0002: hours must be >= 0")
        record = AttendanceRecord(employee_id, _coerce_date(date), status, value)
        self.records.append(record)
        return record

    def records_for(self, employee_id: str) -> List[AttendanceRecord]:
        return [r for r in self.records if r.employee_id == employee_id]

    def total_hours(self, employee_id: str) -> Decimal:
        return sum((r.hours for r in self.records_for(employee_id)), Decimal("0"))

    def __len__(self) -> int:
        return len(self.records)
