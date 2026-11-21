"""M48 Alert — customer_alert.

Purpose
-------
A customer-facing alert with delivery and read status.

Boundary
--------
* Alert record + status only. Dispatch lives in M49.

Code → tests/modules/m48_alert/test_customer_alert.py · 🔒 locked (M48).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional

from modules.m48_alert.alert_priority import AlertPriority

_STATUSES = {"pending", "sent", "read"}


class CustomerAlert:
    """A customer-facing alert."""

    def __init__(self, customer_id: str, message: str, *, channel: str = "push", priority: str = "medium") -> None:
        if not customer_id.strip():
            raise ValueError("CUA-0001: customer_id cannot be empty")
        if not message.strip():
            raise ValueError("CUA-0002: message cannot be empty")
        self.alert_id = uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.message = message.strip()
        self.channel = channel.strip() or "push"
        self.priority = AlertPriority(priority)
        self.status = "pending"
        self.sent_at: Optional[dt.datetime] = None
        self.read_at: Optional[dt.datetime] = None

    def mark_sent(self) -> None:
        self.status = "sent"
        self.sent_at = dt.datetime.now(dt.timezone.utc)

    def mark_read(self) -> None:
        self.status = "read"
        self.read_at = dt.datetime.now(dt.timezone.utc)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "alert_id": self.alert_id,
            "customer_id": self.customer_id,
            "message": self.message,
            "channel": self.channel,
            "priority": self.priority.level,
            "status": self.status,
        }
