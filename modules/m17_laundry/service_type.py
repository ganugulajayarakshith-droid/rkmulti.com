"""M17 Laundry Operations — service_type.

Purpose
-------
Laundry service types.

Boundary
--------
* Reference data only.

Code → tests/modules/m17_laundry/test_service_type.py · 🔒 locked (M17).
"""

from __future__ import annotations

from enum import Enum
from typing import List, Optional


class ServiceType(str, Enum):
    WASH = "wash"
    IRON = "iron"
    DRY_CLEAN = "dry_clean"
    EXPRESS = "express"
    FOLD = "fold"

    @classmethod
    def from_value(cls, value: object) -> Optional["ServiceType"]:
        if isinstance(value, ServiceType):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "ServiceType":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"ST-0001: unknown service type {value!r}")
        return member

    @classmethod
    def all_values(cls) -> List[str]:
        return [m.value for m in cls]
