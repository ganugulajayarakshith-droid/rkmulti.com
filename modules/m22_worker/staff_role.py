"""M22 Worker / Staff — staff_role.

Purpose
-------
Staff role classification.

Boundary
--------
* Reference data only.

Code → tests/modules/m22_worker/test_staff_role.py · 🔒 locked (M22).
"""

from __future__ import annotations

from enum import Enum
from typing import Optional


class StaffRole(str, Enum):
    CASHIER = "cashier"
    DELIVERY = "delivery"
    MANAGER = "manager"
    WORKER = "worker"
    SUPERVISOR = "supervisor"

    @classmethod
    def from_value(cls, value: object) -> Optional["StaffRole"]:
        if isinstance(value, StaffRole):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "StaffRole":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"SR-0001: unknown role {value!r}")
        return member
