"""M30 WhatsApp Operations — whatsapp_delivery_status.

Purpose
-------
Tracks per-message delivery/read status.

Boundary
--------
* Delivery status data.

Code → tests/modules/m30_whatsapp/test_whatsapp_delivery_status.py · 🔒 locked (M30).
"""

from __future__ import annotations

from typing import Dict, Optional


class WhatsAppDeliveryStatus:
    def __init__(self) -> None:
        self._statuses: Dict[str, str] = {}

    def track(self, message_id: str, status: str) -> None:
        if not message_id.strip():
            raise ValueError("WDS-0001: message_id cannot be empty")
        self._statuses[message_id.strip()] = status

    def status_of(self, message_id: str) -> Optional[str]:
        return self._statuses.get(message_id)

    def is_delivered(self, message_id: str) -> bool:
        return self._statuses.get(message_id) in ("delivered", "read")

    def is_read(self, message_id: str) -> bool:
        return self._statuses.get(message_id) == "read"

    def __len__(self) -> int:
        return len(self._statuses)
