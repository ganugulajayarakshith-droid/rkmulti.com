"""M27 AI Chat — chat_response.

Purpose
-------
A chat response with intent and extracted entities.

Boundary
--------
* Response data.

Code → tests/modules/m27_ai_chat/test_chat_response.py · 🔒 locked (M27).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class ChatResponse:
    def __init__(self, text: str, *, intent: Optional[str] = None, entities: Optional[Dict[str, Any]] = None) -> None:
        if not text.strip():
            raise ValueError("CR-0001: text cannot be empty")
        self.text = text.strip()
        self.intent = intent
        self.entities = dict(entities or {})

    def to_dict(self) -> Dict[str, Any]:
        return {
            "text": self.text,
            "intent": self.intent,
            "entities": dict(self.entities),
        }
