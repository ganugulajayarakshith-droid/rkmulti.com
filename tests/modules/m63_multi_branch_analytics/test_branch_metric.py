"""Tests for M63 Multi-Branch Analytics — branch_metric."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m63_multi_branch_analytics.branch_metric import BranchMetricSet


class BranchMetricSetTests(unittest.TestCase):
    def test_set_and_get(self) -> None:
        metrics = BranchMetricSet("B001")
        metrics.set("revenue", "1000")
        metrics.set("orders", "50")
        self.assertEqual(metrics.get("revenue"), Decimal("1000"))
        self.assertEqual(metrics.get("missing"), Decimal("0"))
        self.assertEqual(metrics.metric_names(), ["orders", "revenue"])

    def test_negative_raises(self) -> None:
        metrics = BranchMetricSet("B001")
        with self.assertRaises(ValueError):
            metrics.set("revenue", "-1")

    def test_empty_name_raises(self) -> None:
        metrics = BranchMetricSet("B001")
        with self.assertRaises(ValueError):
            metrics.set("  ", "1")

    def test_empty_branch_raises(self) -> None:
        with self.assertRaises(ValueError):
            BranchMetricSet("  ")


if __name__ == "__main__":
    unittest.main()
