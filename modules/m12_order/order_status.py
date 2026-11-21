"""M12 Order Management — order_status.

Purpose
-------
Order status enum and the allowed status transition flow.

Boundary
--------
* Status data + transition rules.

Code → tests/modules/m12_order/test_order_status.py · 🔒 locked (M12).
"""

from __future__ import annotations

from enum import Enum
from typing import Dict, List, Optional


class OrderStatus(str, Enum):
    DRAFT = "draft"
    CONFIRMED = "confirmed"
    PROCESSING = "processing"
    READY = "ready"
    OUT_FOR_DELIVERY = "out_for_delivery"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

    @classmethod
    def from_value(cls, value: object) -> Optional["OrderStatus"]:
        if isinstance(value, OrderStatus):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "OrderStatus":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"OS-0001: unknown status {value!r}")
        return member


_VALID_TRANSITIONS: Dict[OrderStatus, List[OrderStatus]] = {
    OrderStatus.DRAFT: [OrderStatus.CONFIRMED, OrderStatus.CANCELLED],
    OrderStatus.CONFIRMED: [OrderStatus.PROCESSING, OrderStatus.CANCELLED],
    OrderStatus.PROCESSING: [OrderStatus.READY, OrderStatus.CANCELLED],
    OrderStatus.READY: [OrderStatus.OUT_FOR_DELIVERY, OrderStatus.CANCELLED],
    OrderStatus.OUT_FOR_DELIVERY: [OrderStatus.DELIVERED],
    OrderStatus.DELIVERED: [],
    OrderStatus.CANCELLED: [],
}


def can_transition(from_status: object, to_status: object) -> bool:
    src = OrderStatus.parse(from_status)
    dst = OrderStatus.parse(to_status)
    return dst in _VALID_TRANSITIONS.get(src, [])


def next_statuses(status: object) -> List[str]:
    src = OrderStatus.parse(status)
    return [s.value for s in _VALID_TRANSITIONS.get(src, [])]
