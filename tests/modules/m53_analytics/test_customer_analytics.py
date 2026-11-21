"""Tests for M53 Analytics — customer_analytics."""

from __future__ import annotations

import unittest

from modules.m53_analytics.customer_analytics import CustomerAnalytics


class CustomerAnalyticsTests(unittest.TestCase):
    def test_average_and_top(self) -> None:
        analytics = CustomerAnalytics(
            [
                {"customer_id": "c1", "total_spend": "100"},
                {"customer_id": "c2", "total_spend": "300"},
                {"customer_id": "c3", "total_spend": "200"},
            ]
        )
        self.assertEqual(analytics.average_spend(), 200)
        self.assertEqual(analytics.top_customers(2)[0]["customer_id"], "c2")

    def test_negative_n_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerAnalytics().top_customers(-1)


if __name__ == "__main__":
    unittest.main()
