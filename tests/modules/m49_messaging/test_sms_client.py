"""Tests for M49 Messaging — sms_client."""

from __future__ import annotations

import unittest

from modules.m49_messaging.sms_client import SmsClient


class SmsClientTests(unittest.TestCase):
    def test_send(self) -> None:
        client = SmsClient()
        record = client.send("9876543210", "Hi")
        self.assertEqual(record["channel"], "sms")
        self.assertEqual(len(client), 1)

    def test_empty_message_raises(self) -> None:
        with self.assertRaises(ValueError):
            SmsClient().send("9876543210", " ")


if __name__ == "__main__":
    unittest.main()
