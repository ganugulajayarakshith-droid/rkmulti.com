"""M12 Order Management — order_schedule.

Purpose
-------
Schedules an order for a delivery/pickup date and slot.

Boundary
--------
* Schedule data.

Code → tests/modules/m12_order/test_order_schedule.py · 🔒 locked (M12).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class OrderSchedule:
    def __init__(
        self,
        order_id: str,
        *,
        scheduled_date: Optional[DateLike] = None,
        slot: str = "",
    ) -> None:
        if not order_id.strip():
            raise ValueError("SCH-0001: order_id cannot be empty")
        self.order_id = order_id.strip()
        self.scheduled_date = _coerce_date(scheduled_date)
        self.slot = slot

    def reschedule(self, scheduled_date: Optional[DateLike] = None, slot: str = "") -> None:
        if scheduled_date is not None:
            self.scheduled_date = _coerce_date(scheduled_date)
        self.slot = slot

    @property
    def is_scheduled(self) -> bool:
        return self.scheduled_date is not None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "order_id": self.order_id,
            "scheduled_date": self.scheduled_date.isoformat() if self.scheduled_date else None,
            "slot": self.slot,
        }
