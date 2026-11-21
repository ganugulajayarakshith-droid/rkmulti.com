"""M26 AI Voice — text_to_speech.

Purpose
-------
Text-to-speech result (integration seam; deterministic mock synthesis).

Boundary
--------
* TTS seam.

Code → tests/modules/m26_ai_voice/test_text_to_speech.py · 🔒 locked (M26).
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Optional


@dataclass
class TextToSpeechResult:
    text: str
    audio_ref: str
    voice: str = "female"


class TextToSpeech:
    def synthesize(self, text: str, *, voice: str = "female") -> TextToSpeechResult:
        if not text.strip():
            raise ValueError("TTS-0001: text cannot be empty")
        return TextToSpeechResult(text.strip(), f"audio_{uuid.uuid4().hex}", voice)
