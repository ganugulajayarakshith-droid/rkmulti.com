"""M27 AI Chat — chat_message.

Purpose
-------
A chat message with role and content.

Boundary
--------
* Message data.

Code → tests/modules/m27_ai_chat/test_chat_message.py · 🔒 locked (M27).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Dict, Optional

_VALID_ROLES = {"user", "assistant", "system"}


@dataclass
class ChatMessage:
    role: str
    content: str
    message_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    timestamp: float = field(default_factory=time.time)

    def __post_init__(self) -> None:
        if self.role not in _VALID_ROLES:
            raise ValueError(f"CM-0001: invalid role {self.role!r}")
        if not self.content.strip():
            raise ValueError("CM-0002: content cannot be empty")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "message_id": self.message_id,
            "role": self.role,
            "content": self.content,
        }
