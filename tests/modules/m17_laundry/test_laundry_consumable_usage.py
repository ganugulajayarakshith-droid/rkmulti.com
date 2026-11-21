"""Tests for M17 Laundry — laundry_consumable_usage."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m17_laundry.laundry_consumable_usage import LaundryConsumableUsage


class LaundryConsumableUsageTests(unittest.TestCase):
    def test_total(self) -> None:
        usage = LaundryConsumableUsage()
        usage.record("b1", "detergent", "2")
        usage.record("b2", "detergent", "3")
        self.assertEqual(usage.total_for("detergent"), Decimal("5"))

    def test_negative_raises(self) -> None:
        usage = LaundryConsumableUsage()
        with self.assertRaises(ValueError):
            usage.record("b1", "detergent", "-1")


if __name__ == "__main__":
    unittest.main()
