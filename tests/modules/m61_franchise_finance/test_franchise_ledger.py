"""Tests for M61 Franchise Finance — franchise_ledger."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m61_franchise_finance.franchise_ledger import FranchiseLedger


class FranchiseLedgerTests(unittest.TestCase):
    def test_profit_calculation(self) -> None:
        ledger = FranchiseLedger("F1")
        ledger.add_income("10000", business_line="veg")
        ledger.add_expense("4000", category="cogs", business_line="veg")
        self.assertEqual(ledger.total_income, Decimal("10000"))
        self.assertEqual(ledger.total_expense, Decimal("4000"))
        self.assertEqual(ledger.net_profit, Decimal("6000"))

    def test_empty_ledger(self) -> None:
        ledger = FranchiseLedger("F1")
        self.assertEqual(ledger.net_profit, Decimal("0"))

    def test_by_business_line(self) -> None:
        ledger = FranchiseLedger("F1")
        ledger.add_income("100", business_line="kirana")
        data = ledger.by_business_line()
        self.assertEqual(data["kirana"]["income"], "100")

    def test_invalid_franchise_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            FranchiseLedger("  ")


if __name__ == "__main__":
    unittest.main()
