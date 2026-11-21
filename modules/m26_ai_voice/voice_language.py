"""M26 AI Voice — voice_language.

Purpose
-------
Detects Telugu vs English for voice transcripts.

Boundary
--------
* Language detection.

Code → tests/modules/m26_ai_voice/test_voice_language.py · 🔒 locked (M26).
"""

from __future__ import annotations

from enum import Enum
from typing import Optional


class VoiceLanguageName(str, Enum):
    TELUGU = "telugu"
    ENGLISH = "english"
    MIXED = "mixed"
    UNKNOWN = "unknown"


def _is_telugu(ch: str) -> bool:
    return 0x0C00 <= ord(ch) <= 0x0C7F


def detect_voice_language(text: str) -> VoiceLanguageName:
    telugu = any(_is_telugu(ch) for ch in text)
    latin = any("a" <= ch.lower() <= "z" for ch in text)
    if telugu and latin:
        return VoiceLanguageName.MIXED
    if telugu:
        return VoiceLanguageName.TELUGU
    if latin:
        return VoiceLanguageName.ENGLISH
    return VoiceLanguageName.UNKNOWN


class VoiceLanguage:
    def detect(self, text: str) -> VoiceLanguageName:
        return detect_voice_language(text)
