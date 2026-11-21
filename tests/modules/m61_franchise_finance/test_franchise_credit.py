"""Tests for M61 Franchise Finance — franchise_credit."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m61_franchise_finance.franchise_credit import FranchiseCredit


class FranchiseCreditTests(unittest.TestCase):
    def test_credit_and_payment(self) -> None:
        credit = FranchiseCredit("F1")
        credit.record_credit("1000")
        credit.record_credit("500")
        credit.record_payment("300")
        self.assertEqual(credit.balance(), Decimal("1200"))

    def test_entries(self) -> None:
        credit = FranchiseCredit("F1")
        credit.record_credit("100")
        credit.record_payment("50")
        self.assertEqual(len(credit.entries()), 2)

    def test_invalid_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            FranchiseCredit("  ")


if __name__ == "__main__":
    unittest.main()
