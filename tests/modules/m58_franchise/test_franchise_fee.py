"""Tests for M58 Franchise Management — franchise_fee."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m58_franchise.franchise_fee import FranchiseFee


class FranchiseFeeTests(unittest.TestCase):
    def test_charge_and_totals(self) -> None:
        fees = FranchiseFee()
        fees.charge("F1", "initial", "100000")
        fees.charge("F1", "royalty", "5000")
        fees.charge("F2", "initial", "200000")
        self.assertEqual(fees.total_for("F1"), Decimal("105000"))
        self.assertEqual(fees.total_by_type("initial"), Decimal("300000"))
        self.assertEqual(len(fees), 3)

    def test_invalid_fee_type_raises(self) -> None:
        fees = FranchiseFee()
        with self.assertRaises(ValueError):
            fees.charge("F1", "mystery", "100")

    def test_negative_amount_raises(self) -> None:
        fees = FranchiseFee()
        with self.assertRaises(ValueError):
            fees.charge("F1", "initial", "-1")

    def test_empty_franchise_id_raises(self) -> None:
        fees = FranchiseFee()
        with self.assertRaises(ValueError):
            fees.charge("  ", "initial", "100")


if __name__ == "__main__":
    unittest.main()
