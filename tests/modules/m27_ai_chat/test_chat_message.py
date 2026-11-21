"""Tests for M27 AI Chat — chat_message."""

from __future__ import annotations

import unittest

from modules.m27_ai_chat.chat_message import ChatMessage


class ChatMessageTests(unittest.TestCase):
    def test_create(self) -> None:
        message = ChatMessage("user", "2 kg tomato")
        self.assertEqual(message.role, "user")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            ChatMessage("bot", "x")
        with self.assertRaises(ValueError):
            ChatMessage("user", "  ")


if __name__ == "__main__":
    unittest.main()
