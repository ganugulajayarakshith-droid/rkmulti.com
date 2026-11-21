"""Tests for M06 Search & Discovery — search_analytics."""

from __future__ import annotations

import unittest

from modules.m06_search.search_analytics import SearchAnalytics


class SearchAnalyticsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.analytics = SearchAnalytics()
        self.analytics.record_query("tomato", results_count=5, business_line="veg")
        self.analytics.record_query("tomato", results_count=0)
        self.analytics.record_query("potato", results_count=3, business_line="veg")
        self.analytics.record_click("tomato", "product-1")

    def test_total_queries(self) -> None:
        self.assertEqual(self.analytics.total_queries(), 3)
        self.assertEqual(self.analytics.total_clicks(), 1)

    def test_top_queries(self) -> None:
        self.assertEqual(
            self.analytics.top_queries(), [("tomato", 2), ("potato", 1)]
        )

    def test_zero_result_queries(self) -> None:
        self.assertEqual(self.analytics.zero_result_queries(), [("tomato", 1)])

    def test_zero_result_rate(self) -> None:
        self.assertAlmostEqual(self.analytics.zero_result_rate(), 1 / 3)

    def test_avg_results_per_query(self) -> None:
        self.assertAlmostEqual(self.analytics.avg_results_per_query(), 8 / 3)

    def test_click_through_rate(self) -> None:
        self.assertAlmostEqual(self.analytics.click_through_rate(), 1 / 3)

    def test_business_line_breakdown(self) -> None:
        self.assertEqual(self.analytics.business_line_breakdown(), {"veg": 2})

    def test_trending_queries(self) -> None:
        trending = self.analytics.trending_queries(window_seconds=3600)
        self.assertEqual(trending[0], ("tomato", 3))

    def test_empty_query_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.analytics.record_query("  ")

    def test_click_requires_product_id(self) -> None:
        with self.assertRaises(ValueError):
            self.analytics.record_click("tomato", "")


if __name__ == "__main__":
    unittest.main()
