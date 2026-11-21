"""Tests for M61 Franchise Finance — settlement."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m61_franchise_finance.profit_share import ProfitShareRule
from modules.m61_franchise_finance.settlement import Settlement


class SettlementTests(unittest.TestCase):
    def test_compute_and_net_payable(self) -> None:
        settlement = Settlement("S1", "F1", revenue="10000", expenses="4000", franchisee_advance="1000")
        settlement.compute(ProfitShareRule())
        # gross profit 6000 → franchisee 2940.00, HO 3060.00.
        self.assertEqual(settlement.franchisee_share, Decimal("2940.00"))
        self.assertEqual(settlement.net_payable_to_franchisee, Decimal("1940.00"))
        self.assertEqual(settlement.net_payable_to_head_office, Decimal("3060.00"))

    def test_approve_and_paid(self) -> None:
        settlement = Settlement("S1", "F1", revenue="1000", expenses="0")
        settlement.compute(ProfitShareRule())
        settlement.approve()
        settlement.mark_paid()
        self.assertEqual(settlement.status, "paid")

    def test_approve_before_compute_raises(self) -> None:
        settlement = Settlement("S1", "F1")
        with self.assertRaises(ValueError):
            settlement.approve()

    def test_net_payable_before_compute_raises(self) -> None:
        settlement = Settlement("S1", "F1")
        with self.assertRaises(ValueError):
            _ = settlement.net_payable_to_franchisee

    def test_mark_paid_before_approve_raises(self) -> None:
        settlement = Settlement("S1", "F1")
        with self.assertRaises(ValueError):
            settlement.mark_paid()


if __name__ == "__main__":
    unittest.main()
