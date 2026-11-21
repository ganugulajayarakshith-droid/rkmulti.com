"""Tests for M07 Pricing Engine — price_history."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m07_pricing.price_history import PriceHistory


class PriceHistoryTests(unittest.TestCase):
    def test_record_and_latest(self) -> None:
        history = PriceHistory()
        history.record("p1", "40", "45", source="daily")
        latest = history.latest("p1")
        self.assertEqual(latest.new_price, Decimal("45"))
        self.assertEqual(latest.source, "daily")

    def test_changes_for(self) -> None:
        history = PriceHistory()
        history.record("p1", "40", "42")
        history.record("p1", "42", "44")
        self.assertEqual(len(history.changes_for("p1")), 2)

    def test_latest_unknown(self) -> None:
        history = PriceHistory()
        self.assertIsNone(history.latest("nope"))

    def test_empty_product_id_raises(self) -> None:
        history = PriceHistory()
        with self.assertRaises(ValueError):
            history.record("  ", "1", "2")


if __name__ == "__main__":
    unittest.main()
