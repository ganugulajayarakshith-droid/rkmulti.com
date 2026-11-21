"""Tests for M26 AI Voice — speech_to_text."""

from __future__ import annotations

import unittest

from modules.m26_ai_voice.speech_to_text import SpeechToText


class SpeechToTextTests(unittest.TestCase):
    def test_confident(self) -> None:
        result = SpeechToText().transcribe("hello", confidence="0.9")
        self.assertTrue(result.is_confident())

    def test_not_confident(self) -> None:
        result = SpeechToText().transcribe("hello", confidence="0.5")
        self.assertFalse(result.is_confident())
        self.assertFalse(SpeechToText().transcribe("hello").is_confident())


if __name__ == "__main__":
    unittest.main()
