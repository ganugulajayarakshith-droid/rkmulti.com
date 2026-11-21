"""M22 Worker / Staff — leave_request.

Purpose
-------
A leave request with dates and status.

Boundary
--------
* Leave data.

Code → tests/modules/m22_worker/test_leave_request.py · 🔒 locked (M22).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]

_VALID_STATUS = {"pending", "approved", "rejected"}


def _coerce_date(value: DateLike) -> dt.date:
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class LeaveRequest:
    def __init__(self, leave_id: Optional[str], employee_id: str, *, start_date: DateLike, end_date: DateLike, status: str = "pending") -> None:
        if not employee_id.strip():
            raise ValueError("LR-0001: employee_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"LR-0002: invalid status {status!r}")
        start = _coerce_date(start_date)
        end = _coerce_date(end_date)
        if end < start:
            raise ValueError("LR-0003: end_date before start_date")
        self.leave_id = leave_id or uuid.uuid4().hex
        self.employee_id = employee_id.strip()
        self.start_date = start
        self.end_date = end
        self.status = status

    def duration_days(self) -> int:
        return (self.end_date - self.start_date).days + 1

    def approve(self) -> None:
        self.status = "approved"

    def reject(self) -> None:
        self.status = "rejected"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "leave_id": self.leave_id,
            "employee_id": self.employee_id,
            "start_date": self.start_date.isoformat(),
            "end_date": self.end_date.isoformat(),
            "status": self.status,
        }
