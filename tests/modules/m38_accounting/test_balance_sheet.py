"""Tests for M38 Accounting — balance_sheet."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.balance_sheet import BalanceSheet


class BalanceSheetTests(unittest.TestCase):
    def test_balanced(self) -> None:
        sheet = BalanceSheet(assets="1500", liabilities="500", equity="1000")
        self.assertTrue(sheet.is_balanced)
        self.assertEqual(sheet.liabilities_plus_equity, Decimal("1500"))

    def test_unbalanced(self) -> None:
        sheet = BalanceSheet(assets="1500", liabilities="400", equity="1000")
        self.assertFalse(sheet.is_balanced)

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            BalanceSheet(assets="abc")


if __name__ == "__main__":
    unittest.main()
