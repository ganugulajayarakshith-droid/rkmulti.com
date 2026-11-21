"""Tests for M38 Accounting — journal_entry."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.journal_entry import JournalEntry, JournalLine


class JournalEntryTests(unittest.TestCase):
    def test_balanced_entry(self) -> None:
        entry = JournalEntry("sale", [
            JournalLine("1000", debit="100"),
            JournalLine("4000", credit="100"),
        ])
        self.assertEqual(entry.total_debit, Decimal("100"))
        self.assertEqual(entry.total_credit, Decimal("100"))

    def test_unbalanced_raises(self) -> None:
        with self.assertRaises(ValueError):
            JournalEntry("bad", [JournalLine("1000", debit="100")])

    def test_line_both_sides_raises(self) -> None:
        with self.assertRaises(ValueError):
            JournalLine("1000", debit="10", credit="10")

    def test_line_zero_raises(self) -> None:
        with self.assertRaises(ValueError):
            JournalLine("1000")

    def test_empty_entry_raises(self) -> None:
        with self.assertRaises(ValueError):
            JournalEntry("empty", [])


if __name__ == "__main__":
    unittest.main()
