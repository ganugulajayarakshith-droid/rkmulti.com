"""Tests for M53 Analytics — inventory_analytics."""

from __future__ import annotations

import unittest

from modules.m53_analytics.inventory_analytics import InventoryAnalytics


class InventoryAnalyticsTests(unittest.TestCase):
    def test_total_value_and_low_stock(self) -> None:
        analytics = InventoryAnalytics(
            [
                {"item_id": "a", "quantity": "10", "unit_cost": "5", "reorder_level": "20"},
                {"item_id": "b", "quantity": "30", "unit_cost": "2", "reorder_level": "5"},
            ]
        )
        self.assertEqual(analytics.total_value(), 110)
        self.assertEqual(analytics.low_stock(), ["a"])

    def test_empty_item_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            InventoryAnalytics().add("", "1", "1")


if __name__ == "__main__":
    unittest.main()
