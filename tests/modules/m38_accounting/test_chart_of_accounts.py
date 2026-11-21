"""Tests for M38 Accounting — chart_of_accounts."""

from __future__ import annotations

import unittest

from modules.m38_accounting.chart_of_accounts import Account, ChartOfAccounts


class ChartOfAccountsTests(unittest.TestCase):
    def test_standard_accounts(self) -> None:
        chart = ChartOfAccounts()
        self.assertTrue(chart.has("1000"))
        self.assertEqual(chart.get("4000").account_type, "income")
        self.assertEqual(chart.get("1000").normal_balance, "debit")
        self.assertEqual(chart.get("4000").normal_balance, "credit")

    def test_by_type(self) -> None:
        chart = ChartOfAccounts()
        self.assertTrue(any(a.code == "1000" for a in chart.by_type("asset")))

    def test_add_custom(self) -> None:
        chart = ChartOfAccounts()
        chart.add(Account("7000", "Marketing", "expense"))
        self.assertEqual(chart.get("7000").normal_balance, "debit")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Account("", "x", "asset")
        with self.assertRaises(ValueError):
            Account("1", "x", "bogus")


if __name__ == "__main__":
    unittest.main()
