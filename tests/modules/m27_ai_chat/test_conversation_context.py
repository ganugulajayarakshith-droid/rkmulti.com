"""Tests for M27 AI Chat — conversation_context."""

from __future__ import annotations

import unittest

from modules.m27_ai_chat.conversation_context import ConversationContext


class ConversationContextTests(unittest.TestCase):
    def test_get_set(self) -> None:
        context = ConversationContext("u1", business_line="veg")
        context.set("cart_items", 3)
        self.assertEqual(context.get("cart_items"), 3)
        self.assertEqual(context.business_line, "veg")

    def test_remove(self) -> None:
        context = ConversationContext()
        context.set("a", 1)
        self.assertTrue(context.remove("a"))
        self.assertFalse(context.remove("a"))


if __name__ == "__main__":
    unittest.main()
