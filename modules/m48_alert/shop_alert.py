"""M48 Alert — shop_alert.

Purpose
-------
A shop-level alert (stock, filter change, clearance) with acknowledgement.

Boundary
--------
* Alert record + status only. Dispatch lives in M49.

Code → tests/modules/m48_alert/test_shop_alert.py · 🔒 locked (M48).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional

from modules.m48_alert.alert_priority import AlertPriority

_STATUSES = {"pending", "sent", "acknowledged"}


class ShopAlert:
    """A shop-level alert."""

    def __init__(self, shop_id: str, message: str, *, priority: str = "medium") -> None:
        if not shop_id.strip():
            raise ValueError("SHA-0001: shop_id cannot be empty")
        if not message.strip():
            raise ValueError("SHA-0002: message cannot be empty")
        self.alert_id = uuid.uuid4().hex
        self.shop_id = shop_id.strip()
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
            "shop_id": self.shop_id,
            "message": self.message,
            "priority": self.priority.level,
            "status": self.status,
        }
