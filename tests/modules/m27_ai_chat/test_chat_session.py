"""Tests for M27 AI Chat — chat_session."""

from __future__ import annotations

import unittest

from modules.m27_ai_chat.chat_session import ChatSession


class ChatSessionTests(unittest.TestCase):
    def test_messages(self) -> None:
        session = ChatSession()
        session.add_message("user", "hi")
        session.add_message("assistant", "hello")
        self.assertEqual(len(session), 2)
        self.assertEqual(session.last_message().content, "hello")


if __name__ == "__main__":
    unittest.main()
