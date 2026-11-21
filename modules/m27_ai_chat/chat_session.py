"""M27 AI Chat — chat_session.

Purpose
-------
A chat session holding messages.

Boundary
--------
* Session state.

Code → tests/modules/m27_ai_chat/test_chat_session.py · 🔒 locked (M27).
"""

from __future__ import annotations

import uuid
from typing import List, Optional

from modules.m27_ai_chat.chat_message import ChatMessage


class ChatSession:
    def __init__(self, session_id: Optional[str] = None, user_id: Optional[str] = None) -> None:
        self.session_id = session_id or uuid.uuid4().hex
        self.user_id = user_id
        self.messages: List[ChatMessage] = []

    def add_message(self, role: str, content: str) -> ChatMessage:
        message = ChatMessage(role, content)
        self.messages.append(message)
        return message

    def last_message(self) -> Optional[ChatMessage]:
        return self.messages[-1] if self.messages else None

    def history(self) -> List[ChatMessage]:
        return list(self.messages)

    def __len__(self) -> int:
        return len(self.messages)
