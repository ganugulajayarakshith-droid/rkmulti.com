"""M49 Messaging — whatsapp_client.

Purpose
-------
WhatsApp channel client (simulated): sends messages and records sent items.

Boundary
--------
* Channel send + record only. No template/queue logic.

Code → tests/modules/m49_messaging/test_whatsapp_client.py · 🔒 locked (M49).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, List


class WhatsAppClient:
    """Simulated WhatsApp messaging client."""

    def __init__(self) -> None:
        self._sent: List[Dict[str, str]] = []

    def send(self, to: str, message: str) -> Dict[str, str]:
        if not to.strip():
            raise ValueError("WAC-0001: recipient cannot be empty")
        if not message.strip():
            raise ValueError("WAC-0002: message cannot be empty")
        record = {
            "message_id": uuid.uuid4().hex,
            "channel": "whatsapp",
            "to": to.strip(),
            "message": message,
            "status": "sent",
        }
        self._sent.append(record)
        return dict(record)

    def sent(self) -> List[Dict[str, str]]:
        return [dict(record) for record in self._sent]

    def __len__(self) -> int:
        return len(self._sent)
