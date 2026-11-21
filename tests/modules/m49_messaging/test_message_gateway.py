"""Tests for M49 Messaging — message_gateway."""

from __future__ import annotations

import unittest

from modules.m49_messaging.message_gateway import MessageGateway


class MessageGatewayTests(unittest.TestCase):
    def test_route_whatsapp(self) -> None:
        gateway = MessageGateway()
        record = gateway.send("whatsapp", "9876543210", "Hello")
        self.assertEqual(record["channel"], "whatsapp")
        self.assertEqual(len(gateway), 1)

    def test_invalid_channel_raises(self) -> None:
        with self.assertRaises(ValueError):
            MessageGateway().send("telegram", "9876543210", "Hello")


if __name__ == "__main__":
    unittest.main()
