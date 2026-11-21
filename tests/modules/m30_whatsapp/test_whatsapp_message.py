"""Tests for M30 WhatsApp Operations — whatsapp_message."""

from __future__ import annotations

import unittest

from modules.m30_whatsapp.whatsapp_message import WhatsAppMessage


class WhatsAppMessageTests(unittest.TestCase):
    def test_status_transitions(self) -> None:
        message = WhatsAppMessage("9876543210", "Your order is ready")
        message.mark_sent()
        message.mark_delivered()
        message.mark_read()
        self.assertEqual(message.status, "read")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            WhatsAppMessage("", "body")
        with self.assertRaises(ValueError):
            WhatsAppMessage("9876543210", "  ")


if __name__ == "__main__":
    unittest.main()
