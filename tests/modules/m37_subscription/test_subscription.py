"""Tests for M37 Subscription — subscription."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m37_subscription.subscription import Subscription


class SubscriptionTests(unittest.TestCase):
    def test_create(self) -> None:
        subscription = Subscription(
            "c1", "water", "ro_water", "2", "can", "weekly",
            unit_price="20", start_on=dt.date(2024, 1, 1),
        )
        self.assertTrue(subscription.is_active())
        self.assertEqual(subscription.quantity, Decimal("2"))

    def test_lifecycle(self) -> None:
        subscription = Subscription("c1", "water", "ro_water", "2", "can", "weekly")
        subscription.pause()
        self.assertFalse(subscription.is_active())
        subscription.resume()
        self.assertTrue(subscription.is_active())
        subscription.cancel()
        self.assertEqual(subscription.status, "cancelled")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Subscription("", "water", "ro_water", "2", "can", "weekly")
        with self.assertRaises(ValueError):
            Subscription("c1", "water", "ro_water", "2", "can", "yearly")
        with self.assertRaises(ValueError):
            Subscription("c1", "water", "ro_water", "0", "can", "weekly")


if __name__ == "__main__":
    unittest.main()
