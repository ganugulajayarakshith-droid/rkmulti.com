"""Tests for M48 Alert — customer_alert."""

from __future__ import annotations

import unittest

from modules.m48_alert.customer_alert import CustomerAlert


class CustomerAlertTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        alert = CustomerAlert("c1", "Order confirmed")
        self.assertEqual(alert.status, "pending")
        alert.mark_sent()
        self.assertEqual(alert.status, "sent")
        alert.mark_read()
        self.assertEqual(alert.status, "read")

    def test_empty_message_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerAlert("c1", " ")


if __name__ == "__main__":
    unittest.main()
