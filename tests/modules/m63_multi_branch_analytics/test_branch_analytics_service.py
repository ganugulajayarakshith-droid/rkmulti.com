"""Tests for M63 Multi-Branch Analytics — branch_analytics_service."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.income import Income
from modules.m63_multi_branch_analytics.branch_analytics_service import BranchAnalyticsService
from modules.m63_multi_branch_analytics.branch_metric import BranchMetricSet


class BranchAnalyticsServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.service = BranchAnalyticsService()
        b1 = BranchMetricSet("B001")
        b1.set("revenue", "1000")
        b2 = BranchMetricSet("B002")
        b2.set("revenue", "3000")
        self.service.add_branch(b1)
        self.service.add_branch(b2)

    def test_consolidation(self) -> None:
        self.assertEqual(self.service.total("revenue"), Decimal("4000"))
        self.assertEqual(self.service.branch_count(), 2)

    def test_compare(self) -> None:
        result = self.service.compare("revenue")
        self.assertEqual(result["best"], "B002")
        self.assertEqual(result["ranking"], ["B002", "B001"])

    def test_report(self) -> None:
        self.service.add_income(Income("5000", business_line="veg"))
        self.assertEqual(self.service.report().total_income, Decimal("5000"))


if __name__ == "__main__":
    unittest.main()
