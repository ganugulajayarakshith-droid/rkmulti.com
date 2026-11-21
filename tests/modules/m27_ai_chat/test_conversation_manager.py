"""Tests for M27 AI Chat — conversation_manager."""

from __future__ import annotations

import unittest

from modules.m27_ai_chat.conversation_manager import ConversationManager


class ConversationManagerTests(unittest.TestCase):
    def test_session_lifecycle(self) -> None:
        manager = ConversationManager()
        session = manager.create_session("u1")
        self.assertIs(manager.get_session(session.session_id), session)
        self.assertEqual(manager.active_sessions(), 1)
        self.assertTrue(manager.end_session(session.session_id))
        self.assertIsNone(manager.get_session(session.session_id))


if __name__ == "__main__":
    unittest.main()
