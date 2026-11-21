"""Tests for M63 Multi-Branch Analytics — branch_scorecard."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m63_multi_branch_analytics.branch_scorecard import BranchScorecard


class BranchScorecardTests(unittest.TestCase):
    def test_weighted_score(self) -> None:
        scorecard = BranchScorecard(weights={"revenue": "2", "orders": "1"})
        self.assertEqual(scorecard.score({"revenue": "100", "orders": "50"}), Decimal("250.00"))

    def test_missing_metric_defaults_to_zero(self) -> None:
        scorecard = BranchScorecard(weights={"revenue": "2"})
        self.assertEqual(scorecard.score({"orders": "50"}), Decimal("0.00"))

    def test_negative_weight_raises(self) -> None:
        scorecard = BranchScorecard()
        with self.assertRaises(ValueError):
            scorecard.set_weight("revenue", "-1")


if __name__ == "__main__":
    unittest.main()
