"""M30 WhatsApp Operations — whatsapp_conversation.

Purpose
-------
A conversation thread of WhatsApp messages.

Boundary
--------
* Conversation data.

Code → tests/modules/m30_whatsapp/test_whatsapp_conversation.py · 🔒 locked (M30).
"""

from __future__ import annotations

import uuid
from typing import List, Optional

from modules.m30_whatsapp.whatsapp_message import WhatsAppMessage


class WhatsAppConversation:
    def __init__(self, conversation_id: Optional[str] = None, phone: Optional[str] = None) -> None:
        self.conversation_id = conversation_id or uuid.uuid4().hex
        self.phone = phone
        self.messages: List[WhatsAppMessage] = []

    def add_message(self, message: WhatsAppMessage) -> None:
        self.messages.append(message)

    def last_message(self) -> Optional[WhatsAppMessage]:
        return self.messages[-1] if self.messages else None

    def history(self) -> List[WhatsAppMessage]:
        return list(self.messages)

    def __len__(self) -> int:
        return len(self.messages)
