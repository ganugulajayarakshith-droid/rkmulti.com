"""Tests for M61 Franchise Finance — profit_share."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m61_franchise_finance.profit_share import ProfitShareRule


class ProfitShareRuleTests(unittest.TestCase):
    def test_default_49_51(self) -> None:
        rule = ProfitShareRule()
        allocation = rule.allocate("10000")
        self.assertEqual(allocation["franchisee"], Decimal("4900.00"))
        self.assertEqual(allocation["head_office"], Decimal("5100.00"))

    def test_custom_split(self) -> None:
        rule = ProfitShareRule(franchisee_percent="60", head_office_percent="40")
        self.assertEqual(rule.share_for("franchisee", "1000"), Decimal("600.00"))
        self.assertEqual(rule.share_for("head_office", "1000"), Decimal("400.00"))

    def test_loss_is_shared(self) -> None:
        rule = ProfitShareRule()
        allocation = rule.allocate("-100")
        self.assertEqual(allocation["franchisee"], Decimal("-49.00"))
        self.assertEqual(allocation["head_office"], Decimal("-51.00"))

    def test_sum_not_100_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProfitShareRule(franchisee_percent="40", head_office_percent="40")

    def test_percent_out_of_range_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProfitShareRule(franchisee_percent="101", head_office_percent="-1")

    def test_unknown_party_raises(self) -> None:
        rule = ProfitShareRule()
        with self.assertRaises(ValueError):
            rule.share_for("mystery", "100")


if __name__ == "__main__":
    unittest.main()
