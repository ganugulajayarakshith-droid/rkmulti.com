"""M30 WhatsApp Operations — whatsapp_client.

Purpose
-------
WhatsApp client seam (mock) that sends and receives messages.

Boundary
--------
* Integration seam. No real WhatsApp API.

Code → tests/modules/m30_whatsapp/test_whatsapp_client.py · 🔒 locked (M30).
"""

from __future__ import annotations

from typing import List

from modules.m30_whatsapp.whatsapp_message import WhatsAppMessage


class WhatsAppClient:
    def __init__(self, name: str = "mock_whatsapp") -> None:
        self.name = name
        self._sent: List[WhatsAppMessage] = []
        self._inbox: List[WhatsAppMessage] = []

    def send(self, to_number: str, body: str) -> WhatsAppMessage:
        message = WhatsAppMessage(to_number, body)
        message.mark_sent()
        self._sent.append(message)
        return message

    def receive(self, from_number: str, body: str) -> WhatsAppMessage:
        message = WhatsAppMessage(from_number, body, from_number=from_number, status="delivered")
        self._inbox.append(message)
        return message

    def inbox(self) -> List[WhatsAppMessage]:
        return list(self._inbox)

    def sent(self) -> List[WhatsAppMessage]:
        return list(self._sent)

    def __len__(self) -> int:
        return len(self._sent) + len(self._inbox)
