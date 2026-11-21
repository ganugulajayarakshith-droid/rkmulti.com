"""Tests for M26 AI Voice — voice_input."""

from __future__ import annotations

import unittest

from modules.m26_ai_voice.voice_input import VoiceInput


class VoiceInputTests(unittest.TestCase):
    def test_create(self) -> None:
        voice = VoiceInput(audio_ref="audio_1", language="te", duration_seconds="3.5")
        self.assertEqual(voice.duration_seconds, 3.5)

    def test_generated_id(self) -> None:
        self.assertTrue(VoiceInput().input_id)


if __name__ == "__main__":
    unittest.main()
