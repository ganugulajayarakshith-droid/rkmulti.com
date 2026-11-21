"""M26 AI Voice — voice_session.

Purpose
-------
A voice interaction session accumulating transcript.

Boundary
--------
* Session state.

Code → tests/modules/m26_ai_voice/test_voice_session.py · 🔒 locked (M26).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, List, Optional


class VoiceSession:
    def __init__(self, session_id: Optional[str] = None, user_id: Optional[str] = None) -> None:
        self.session_id = session_id or uuid.uuid4().hex
        self.user_id = user_id
        self.transcript: List[str] = []
        self.state = "listening"

    def add_text(self, text: str) -> None:
        if text.strip():
            self.transcript.append(text.strip())

    @property
    def full_transcript(self) -> str:
        return " ".join(self.transcript)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "session_id": self.session_id,
            "user_id": self.user_id,
            "state": self.state,
            "transcript": self.full_transcript,
        }
