"""Tests for M27 AI Chat — chat_response."""

from __future__ import annotations

import unittest

from modules.m27_ai_chat.chat_response import ChatResponse


class ChatResponseTests(unittest.TestCase):
    def test_create(self) -> None:
        response = ChatResponse("Your order is confirmed", intent="order.confirm", entities={"qty": "2"})
        self.assertEqual(response.entities, {"qty": "2"})

    def test_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            ChatResponse("  ")


if __name__ == "__main__":
    unittest.main()
