"""Tests for M53 Analytics — profit_analytics."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m53_analytics.profit_analytics import ProfitAnalytics


class ProfitAnalyticsTests(unittest.TestCase):
    def test_profit_and_margin(self) -> None:
        analytics = ProfitAnalytics()
        analytics.add("veg", "100", "60")
        analytics.add("kirana", "200", "180")
        self.assertEqual(analytics.total_profit(), 60)
        self.assertEqual(analytics.margin("veg"), Decimal("0.4"))

    def test_empty_business_line_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProfitAnalytics().add(" ", "1", "1")


if __name__ == "__main__":
    unittest.main()
