"""Tests for M26 AI Voice — voice_language."""

from __future__ import annotations

import unittest

from modules.m26_ai_voice.voice_language import VoiceLanguage, VoiceLanguageName


class VoiceLanguageTests(unittest.TestCase):
    def test_detect(self) -> None:
        lang = VoiceLanguage()
        self.assertEqual(lang.detect("tomato"), VoiceLanguageName.ENGLISH)
        self.assertEqual(lang.detect("టమోటా"), VoiceLanguageName.TELUGU)


if __name__ == "__main__":
    unittest.main()
