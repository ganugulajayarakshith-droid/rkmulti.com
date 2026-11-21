"""M22 Worker / Staff — employee.

Purpose
-------
An employee (worker/staff) value object.

Boundary
--------
* Reference data only.

Code → tests/modules/m22_worker/test_employee.py · 🔒 locked (M22).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional, Union

from modules.m22_worker.staff_role import StaffRole

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class Employee:
    def __init__(self, employee_id: str, name: str, *, phone: Optional[str] = None, role: Optional[str] = None, join_date: Optional[DateLike] = None, status: str = "active") -> None:
        if not employee_id.strip():
            raise ValueError("EMP-0001: employee_id cannot be empty")
        if not name.strip():
            raise ValueError("EMP-0002: name cannot be empty")
        self.employee_id = employee_id.strip()
        self.name = name.strip()
        self.phone = phone
        self.role = StaffRole.parse(role).value if role else None
        self.join_date = _coerce_date(join_date)
        self.status = status

    @property
    def is_active(self) -> bool:
        return self.status == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "phone": self.phone,
            "role": self.role,
            "join_date": self.join_date.isoformat() if self.join_date else None,
            "status": self.status,
        }
