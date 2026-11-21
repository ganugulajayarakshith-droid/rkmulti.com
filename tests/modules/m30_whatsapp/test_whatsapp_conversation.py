"""Tests for M30 WhatsApp Operations — whatsapp_conversation."""

from __future__ import annotations

import unittest

from modules.m30_whatsapp.whatsapp_conversation import WhatsAppConversation
from modules.m30_whatsapp.whatsapp_message import WhatsAppMessage


class WhatsAppConversationTests(unittest.TestCase):
    def test_messages(self) -> None:
        conversation = WhatsAppConversation(phone="9876543210")
        conversation.add_message(WhatsAppMessage("9876543210", "hi"))
        conversation.add_message(WhatsAppMessage("9876543210", "hello"))
        self.assertEqual(len(conversation), 2)
        self.assertEqual(conversation.last_message().body, "hello")


if __name__ == "__main__":
    unittest.main()
