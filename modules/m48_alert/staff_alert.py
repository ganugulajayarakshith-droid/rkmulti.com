"""M48 Alert — staff_alert.

Purpose
-------
A staff/delivery alert with assignment and acknowledgement status.

Boundary
--------
* Alert record + status only. Dispatch lives in M49.

Code → tests/modules/m48_alert/test_staff_alert.py · 🔒 locked (M48).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional

from modules.m48_alert.alert_priority import AlertPriority

_STATUSES = {"pending", "sent", "acknowledged"}


class StaffAlert:
    """A staff-facing alert."""

    def __init__(self, staff_id: str, message: str, *, priority: str = "medium") -> None:
        if not staff_id.strip():
            raise ValueError("STA-0001: staff_id cannot be empty")
        if not message.strip():
            raise ValueError("STA-0002: message cannot be empty")
        self.alert_id = uuid.uuid4().hex
        self.staff_id = staff_id.strip()
        self.message = message.strip()
        self.priority = AlertPriority(priority)
        self.status = "pending"
        self.acknowledged_at: Optional[dt.datetime] = None

    def mark_sent(self) -> None:
        self.status = "sent"

    def acknowledge(self) -> None:
        self.status = "acknowledged"
        self.acknowledged_at = dt.datetime.now(dt.timezone.utc)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "alert_id": self.alert_id,
            "staff_id": self.staff_id,
            "message": self.message,
            "priority": self.priority.level,
            "status": self.status,
        }
