"""Tests for M38 Accounting — debit_note."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.debit_note import DebitNote
from modules.m38_accounting.ledger import Ledger


class DebitNoteTests(unittest.TestCase):
    def test_post(self) -> None:
        ledger = Ledger()
        note = DebitNote("80", supplier_id="s1")
        note.post(ledger)
        self.assertEqual(ledger.account_balance("2000"), Decimal("80"))
        self.assertEqual(ledger.account_balance("5000"), Decimal("-80"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            DebitNote("0", supplier_id="s1")
        with self.assertRaises(ValueError):
            DebitNote("10", supplier_id="")


if __name__ == "__main__":
    unittest.main()
