"""Tests for M63 Multi-Branch Analytics — consolidation."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m63_multi_branch_analytics.branch_metric import BranchMetricSet
from modules.m63_multi_branch_analytics.consolidation import Consolidation


class ConsolidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.consolidation = Consolidation()
        b1 = BranchMetricSet("B001")
        b1.set("revenue", "1000")
        b1.set("orders", "50")
        b2 = BranchMetricSet("B002")
        b2.set("revenue", "2000")
        self.consolidation.add(b1)
        self.consolidation.add(b2)

    def test_totals(self) -> None:
        self.assertEqual(self.consolidation.total_for("revenue"), Decimal("3000"))
        self.assertEqual(self.consolidation.totals()["orders"], Decimal("50"))

    def test_branch_values(self) -> None:
        self.assertEqual(self.consolidation.branch_values("revenue")["B002"], Decimal("2000"))

    def test_duplicate_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.consolidation.add(BranchMetricSet("B001"))

    def test_branches(self) -> None:
        self.assertEqual(self.consolidation.branches(), ["B001", "B002"])


if __name__ == "__main__":
    unittest.main()
