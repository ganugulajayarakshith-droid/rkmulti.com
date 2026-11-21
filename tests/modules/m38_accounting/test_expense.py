"""Tests for M38 Accounting — expense."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.expense import Expense
from modules.m38_accounting.ledger import Ledger


class ExpenseTests(unittest.TestCase):
    def test_post(self) -> None:
        ledger = Ledger()
        expense = Expense("200", category="rent")
        expense.post(ledger)
        self.assertEqual(ledger.account_balance("6000"), Decimal("200"))
        self.assertEqual(ledger.account_balance("1000"), Decimal("-200"))

    def test_category_maps_account(self) -> None:
        self.assertEqual(Expense("10", category="salaries").account_code, "6100")
        self.assertEqual(Expense("10", category="unknown").account_code, "6000")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Expense("0")


if __name__ == "__main__":
    unittest.main()
