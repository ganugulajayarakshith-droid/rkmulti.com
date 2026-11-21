"""Tests for M38 Accounting — ledger."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.journal_entry import JournalEntry, JournalLine
from modules.m38_accounting.ledger import Ledger


class LedgerTests(unittest.TestCase):
    def _entry(self, amount: str = "100") -> JournalEntry:
        return JournalEntry("sale", [
            JournalLine("1000", debit=amount),
            JournalLine("4000", credit=amount),
        ])

    def test_post_and_balance(self) -> None:
        ledger = Ledger()
        ledger.post(self._entry())
        self.assertEqual(len(ledger), 1)
        self.assertEqual(ledger.account_balance("1000"), Decimal("100"))
        self.assertEqual(ledger.account_balance("4000"), Decimal("-100"))

    def test_unknown_account_raises(self) -> None:
        ledger = Ledger()
        with self.assertRaises(ValueError):
            ledger.post(JournalEntry("x", [
                JournalLine("9999", debit="10"),
                JournalLine("4000", credit="10"),
            ]))

    def test_totals(self) -> None:
        ledger = Ledger()
        ledger.post(self._entry("100"))
        ledger.post(self._entry("50"))
        self.assertEqual(ledger.total_debits(), Decimal("150"))
        self.assertEqual(ledger.total_credits(), Decimal("150"))


if __name__ == "__main__":
    unittest.main()
