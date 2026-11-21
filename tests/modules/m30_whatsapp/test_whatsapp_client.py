"""Tests for M30 WhatsApp Operations — whatsapp_client."""

from __future__ import annotations

import unittest

from modules.m30_whatsapp.whatsapp_client import WhatsAppClient


class WhatsAppClientTests(unittest.TestCase):
    def test_send(self) -> None:
        client = WhatsAppClient()
        message = client.send("9876543210", "hello")
        self.assertEqual(message.status, "sent")
        self.assertEqual(len(client.sent()), 1)

    def test_receive(self) -> None:
        client = WhatsAppClient()
        message = client.receive("9876543210", "hi")
        self.assertEqual(message.status, "delivered")
        self.assertEqual(len(client.inbox()), 1)


if __name__ == "__main__":
    unittest.main()
