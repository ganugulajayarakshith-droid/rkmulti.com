"""Tests for M63 Multi-Branch Analytics — branch_comparison."""

from __future__ import annotations

import unittest

from modules.m63_multi_branch_analytics.branch_comparison import BranchComparison


class BranchComparisonTests(unittest.TestCase):
    def test_compare_and_rank(self) -> None:
        comparison = BranchComparison()
        result = comparison.compare("revenue", {"B001": "1000", "B002": "3000", "B003": "2000"})
        self.assertEqual(result["best"], "B002")
        self.assertEqual(result["worst"], "B001")
        self.assertEqual(result["ranking"], ["B002", "B003", "B001"])

    def test_rank(self) -> None:
        comparison = BranchComparison()
        self.assertEqual(comparison.rank("revenue", {"B001": "10", "B002": "20"}), ["B002", "B001"])

    def test_empty_raises(self) -> None:
        comparison = BranchComparison()
        with self.assertRaises(ValueError):
            comparison.compare("revenue", {})


if __name__ == "__main__":
    unittest.main()
