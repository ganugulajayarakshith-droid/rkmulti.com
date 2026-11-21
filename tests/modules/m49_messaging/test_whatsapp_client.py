"""Tests for M49 Messaging — whatsapp_client."""

from __future__ import annotations

import unittest

from modules.m49_messaging.whatsapp_client import WhatsAppClient


class WhatsAppClientTests(unittest.TestCase):
    def test_send(self) -> None:
        client = WhatsAppClient()
        record = client.send("9876543210", "Hello")
        self.assertEqual(record["channel"], "whatsapp")
        self.assertEqual(record["status"], "sent")
        self.assertEqual(len(client), 1)

    def test_empty_recipient_raises(self) -> None:
        with self.assertRaises(ValueError):
            WhatsAppClient().send(" ", "Hello")


if __name__ == "__main__":
    unittest.main()
