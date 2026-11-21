"""M20 Delivery & Pickup — delivery_status.

Purpose
-------
Delivery status enum.

Boundary
--------
* Reference data only.

Code → tests/modules/m20_delivery/test_delivery_status.py · 🔒 locked (M20).
"""

from __future__ import annotations

from enum import Enum
from typing import Optional


class DeliveryStatus(str, Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    PICKED_UP = "picked_up"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    FAILED = "failed"
    CANCELLED = "cancelled"

    @classmethod
    def from_value(cls, value: object) -> Optional["DeliveryStatus"]:
        if isinstance(value, DeliveryStatus):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "DeliveryStatus":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"DS-0001: unknown status {value!r}")
        return member
