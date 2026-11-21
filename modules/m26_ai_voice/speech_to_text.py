"""M26 AI Voice — speech_to_text.

Purpose
-------
Speech-to-text result with confidence (integration seam; deterministic
mock transcription for offline testing).

Boundary
--------
* STT seam + confidence check.

Code → tests/modules/m26_ai_voice/test_speech_to_text.py · 🔒 locked (M26).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, Optional


@dataclass
class SpeechToTextResult:
    transcript: str
    confidence: Optional[Decimal] = None
    language: str = "en"

    def is_confident(self, threshold: object = Decimal("0.7")) -> bool:
        if self.confidence is None:
            return False
        return self.confidence >= Decimal(str(threshold))


class SpeechToText:
    def transcribe(self, transcript: str = "", *, confidence: object = None, language: str = "en") -> SpeechToTextResult:
        return SpeechToTextResult(transcript, Decimal(str(confidence)) if confidence is not None else None, language)
