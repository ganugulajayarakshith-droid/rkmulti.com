"""M26 AI Voice — voice_input.

Purpose
-------
A voice input record (audio reference + language + duration).

Boundary
--------
* Input data (integration seam).

Code → tests/modules/m26_ai_voice/test_voice_input.py · 🔒 locked (M26).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional


class VoiceInput:
    def __init__(self, input_id: Optional[str] = None, audio_ref: Optional[str] = None, *, language: str = "en", duration_seconds: object = None) -> None:
        self.input_id = input_id or uuid.uuid4().hex
        self.audio_ref = audio_ref
        self.language = language
        self.duration_seconds = Decimal(str(duration_seconds)) if duration_seconds is not None else None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "input_id": self.input_id,
            "audio_ref": self.audio_ref,
            "language": self.language,
            "duration_seconds": str(self.duration_seconds) if self.duration_seconds is not None else None,
        }
