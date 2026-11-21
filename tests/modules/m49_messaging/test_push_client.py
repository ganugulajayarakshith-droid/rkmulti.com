"""Tests for M49 Messaging — push_client."""

from __future__ import annotations

import unittest

from modules.m49_messaging.push_client import PushClient


class PushClientTests(unittest.TestCase):
    def test_send(self) -> None:
        client = PushClient()
        record = client.send("device-1", "Hi")
        self.assertEqual(record["channel"], "push")
        self.assertEqual(len(client), 1)

    def test_empty_recipient_raises(self) -> None:
        with self.assertRaises(ValueError):
            PushClient().send(" ", "Hi")


if __name__ == "__main__":
    unittest.main()
