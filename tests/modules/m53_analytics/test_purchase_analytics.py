"""Tests for M53 Analytics — purchase_analytics."""

from __future__ import annotations

import unittest

from modules.m53_analytics.purchase_analytics import PurchaseAnalytics


class PurchaseAnalyticsTests(unittest.TestCase):
    def test_aggregates(self) -> None:
        analytics = PurchaseAnalytics()
        analytics.add("100", "s1")
        analytics.add("50", "s2")
        self.assertEqual(analytics.total_purchases(), 150)
        self.assertEqual(analytics.by_supplier()["s2"], 50)

    def test_zero_amount_raises(self) -> None:
        with self.assertRaises(ValueError):
            PurchaseAnalytics().add("0", "s1")


if __name__ == "__main__":
    unittest.main()
