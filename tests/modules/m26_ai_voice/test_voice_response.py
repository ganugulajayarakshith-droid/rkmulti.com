"""Tests for M26 AI Voice — voice_response."""

from __future__ import annotations

import unittest

from modules.m26_ai_voice.voice_response import VoiceResponse


class VoiceResponseTests(unittest.TestCase):
    def test_create(self) -> None:
        response = VoiceResponse("Order confirmed", intent="order.confirm")
        self.assertEqual(response.intent, "order.confirm")

    def test_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            VoiceResponse("  ")


if __name__ == "__main__":
    unittest.main()
