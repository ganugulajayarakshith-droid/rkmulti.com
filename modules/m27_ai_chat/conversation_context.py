"""M27 AI Chat — conversation_context.

Purpose
-------
Key/value context carried through a conversation.

Boundary
--------
* Context data.

Code → tests/modules/m27_ai_chat/test_conversation_context.py · 🔒 locked (M27).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class ConversationContext:
    def __init__(self, user_id: Optional[str] = None, *, business_line: Optional[str] = None) -> None:
        self.user_id = user_id
        self.business_line = business_line
        self._data: Dict[str, Any] = {}

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def remove(self, key: str) -> bool:
        return self._data.pop(key, None) is not None

    def to_dict(self) -> Dict[str, Any]:
        data = dict(self._data)
        data["user_id"] = self.user_id
        data["business_line"] = self.business_line
        return data
