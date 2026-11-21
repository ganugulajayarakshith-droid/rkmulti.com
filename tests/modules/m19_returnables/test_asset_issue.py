"""Tests for M19 Returnables — asset_issue."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m19_returnables.asset_issue import AssetIssue


class AssetIssueTests(unittest.TestCase):
    def test_deposit_total(self) -> None:
        issue = AssetIssue(None, "c1", "water_can", "3", deposit_per_unit="150")
        self.assertEqual(issue.deposit_total, Decimal("450"))

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            AssetIssue(None, "c1", "nope", "1")


if __name__ == "__main__":
    unittest.main()
