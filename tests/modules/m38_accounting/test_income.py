"""Tests for M38 Accounting — income."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.income import Income
from modules.m38_accounting.ledger import Ledger


class IncomeTests(unittest.TestCase):
    def test_post(self) -> None:
        ledger = Ledger()
        income = Income("500", business_line="veg")
        entry = income.post(ledger)
        self.assertEqual(entry.total_debit, Decimal("500"))
        self.assertEqual(ledger.account_balance("4000"), Decimal("-500"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Income("0")
        with self.assertRaises(ValueError):
            Income("-10")


if __name__ == "__main__":
    unittest.main()
