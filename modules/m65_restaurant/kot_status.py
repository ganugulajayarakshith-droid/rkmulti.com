"""M65 Restaurant — kot_status.

Purpose
-------
Kitchen order ticket (KOT) stage enum and the allowed stage flow:

    NEW -> ACCEPTED -> PREPARING -> READY -> OUT_FOR_DELIVERY -> DELIVERED
"""

from __future__ import annotations

from enum import Enum
from typing import Dict, List, Optional


class KotStatus(str, Enum):
    NEW = "new"
    ACCEPTED = "accepted"
    PREPARING = "preparing"
    READY = "ready"
    OUT_FOR_DELIVERY = "out_for_delivery"
    DELIVERED = "delivered"

    @classmethod
    def from_value(cls, value: object) -> Optional["KotStatus"]:
        if isinstance(value, KotStatus):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "KotStatus":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"KOT-0006: unknown status {value!r}")
        return member


_VALID_TRANSITIONS: Dict[KotStatus, List[KotStatus]] = {
    KotStatus.NEW: [KotStatus.ACCEPTED],
    KotStatus.ACCEPTED: [KotStatus.PREPARING],
    KotStatus.PREPARING: [KotStatus.READY],
    KotStatus.READY: [KotStatus.OUT_FOR_DELIVERY],
    KotStatus.OUT_FOR_DELIVERY: [KotStatus.DELIVERED],
    KotStatus.DELIVERED: [],
}

# Stages that still require kitchen / delivery attention (excludes DELIVERED).
ACTIVE_STATUSES: List[str] = [
    member.value for member in KotStatus if member is not KotStatus.DELIVERED
]


def can_transition(from_status: object, to_status: object) -> bool:
    src = KotStatus.parse(from_status)
    dst = KotStatus.parse(to_status)
    return dst in _VALID_TRANSITIONS.get(src, [])


def next_statuses(status: object) -> List[str]:
    src = KotStatus.parse(status)
    return [s.value for s in _VALID_TRANSITIONS.get(src, [])]
