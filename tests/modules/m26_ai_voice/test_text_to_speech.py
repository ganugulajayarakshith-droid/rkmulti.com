"""Tests for M26 AI Voice — text_to_speech."""

from __future__ import annotations

import unittest

from modules.m26_ai_voice.text_to_speech import TextToSpeech


class TextToSpeechTests(unittest.TestCase):
    def test_synthesize(self) -> None:
        result = TextToSpeech().synthesize("Hello", voice="male")
        self.assertTrue(result.audio_ref.startswith("audio_"))
        self.assertEqual(result.voice, "male")

    def test_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            TextToSpeech().synthesize("  ")


if __name__ == "__main__":
    unittest.main()
