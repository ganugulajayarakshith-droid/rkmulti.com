"""Tests for M53 Analytics — sales_analytics."""

from __future__ import annotations

import unittest

from modules.m53_analytics.sales_analytics import SalesAnalytics


class SalesAnalyticsTests(unittest.TestCase):
    def test_aggregates(self) -> None:
        analytics = SalesAnalytics()
        analytics.add("100", "veg")
        analytics.add("300", "kirana")
        self.assertEqual(analytics.total_sales(), 400)
        self.assertEqual(analytics.average_order_value(), 200)
        self.assertEqual(analytics.by_business_line()["veg"], 100)

    def test_zero_amount_raises(self) -> None:
        with self.assertRaises(ValueError):
            SalesAnalytics().add("0", "veg")


if __name__ == "__main__":
    unittest.main()
