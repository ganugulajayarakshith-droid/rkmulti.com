"""Tests for M38 Accounting — credit_note."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.credit_note import CreditNote
from modules.m38_accounting.ledger import Ledger


class CreditNoteTests(unittest.TestCase):
    def test_post(self) -> None:
        ledger = Ledger()
        note = CreditNote("100", customer_id="c1")
        note.post(ledger)
        self.assertEqual(ledger.account_balance("4000"), Decimal("100"))
        self.assertEqual(ledger.account_balance("1200"), Decimal("-100"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CreditNote("0", customer_id="c1")
        with self.assertRaises(ValueError):
            CreditNote("10", customer_id="")


if __name__ == "__main__":
    unittest.main()
