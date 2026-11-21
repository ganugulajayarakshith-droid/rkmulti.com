"""M26 AI Voice — voice_response.

Purpose
-------
A voice response to the customer.

Boundary
--------
* Response data.

Code → tests/modules/m26_ai_voice/test_voice_response.py · 🔒 locked (M26).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class VoiceResponse:
    def __init__(self, text: str, *, intent: Optional[str] = None, status: str = "success") -> None:
        if not text.strip():
            raise ValueError("VR-0001: text cannot be empty")
        self.text = text.strip()
        self.intent = intent
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "text": self.text,
            "intent": self.intent,
            "status": self.status,
        }
