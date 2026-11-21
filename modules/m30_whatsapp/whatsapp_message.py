"""M30 WhatsApp Operations — whatsapp_message.

Purpose
-------
A WhatsApp message with delivery status transitions.

Boundary
--------
* Message data only.

Code → tests/modules/m30_whatsapp/test_whatsapp_message.py · 🔒 locked (M30).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Dict, Optional

_VALID_STATUS = {"pending", "sent", "delivered", "read", "failed"}


@dataclass
class WhatsAppMessage:
    to_number: str
    body: str
    message_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    from_number: Optional[str] = None
    status: str = "pending"
    timestamp: float = field(default_factory=time.time)

    def __post_init__(self) -> None:
        if not self.to_number.strip():
            raise ValueError("WM-0001: to_number cannot be empty")
        if not self.body.strip():
            raise ValueError("WM-0002: body cannot be empty")
        if self.status not in _VALID_STATUS:
            raise ValueError(f"WM-0003: invalid status {self.status!r}")

    def mark_sent(self) -> None:
        self.status = "sent"

    def mark_delivered(self) -> None:
        self.status = "delivered"

    def mark_read(self) -> None:
        self.status = "read"

    def mark_failed(self) -> None:
        self.status = "failed"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "message_id": self.message_id,
            "to_number": self.to_number,
            "from_number": self.from_number,
            "body": self.body,
            "status": self.status,
        }
