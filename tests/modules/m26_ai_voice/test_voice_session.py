"""Tests for M26 AI Voice — voice_session."""

from __future__ import annotations

import unittest

from modules.m26_ai_voice.voice_session import VoiceSession


class VoiceSessionTests(unittest.TestCase):
    def test_transcript(self) -> None:
        session = VoiceSession()
        session.add_text("2 cans water")
        session.add_text("and 5 kg vegetables")
        self.assertEqual(session.full_transcript, "2 cans water and 5 kg vegetables")


if __name__ == "__main__":
    unittest.main()
