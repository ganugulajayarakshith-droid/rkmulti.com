"""M17 Laundry Operations — pickup_slot.

Purpose
-------
A pickup/delivery time slot.

Boundary
--------
* Slot data + status.

Code → tests/modules/m17_laundry/test_pickup_slot.py · 🔒 locked (M17).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]

_VALID_STATUS = {"available", "booked", "completed", "cancelled"}


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class PickupSlot:
    def __init__(self, slot_id: str, *, date: Optional[DateLike] = None, time: str = "", status: str = "available") -> None:
        if not slot_id.strip():
            raise ValueError("PS-0001: slot_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"PS-0002: invalid status {status!r}")
        self.slot_id = slot_id.strip()
        self.date = _coerce_date(date)
        self.time = time
        self.status = status

    def book(self) -> None:
        if self.status != "available":
            raise ValueError("PS-0003: slot is not available")
        self.status = "booked"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "slot_id": self.slot_id,
            "date": self.date.isoformat() if self.date else None,
            "time": self.time,
            "status": self.status,
        }
