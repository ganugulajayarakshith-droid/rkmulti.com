"""Tests for M38 Accounting — bank_transaction."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.bank_transaction import BankTransaction


class BankTransactionTests(unittest.TestCase):
    def test_create(self) -> None:
        txn = BankTransaction("1000", "deposit", bank_account="hdfc-1")
        self.assertEqual(txn.amount, Decimal("1000"))
        self.assertEqual(txn.bank_account, "hdfc-1")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            BankTransaction("10", "bogus")
        with self.assertRaises(ValueError):
            BankTransaction("0", "deposit")
        with self.assertRaises(ValueError):
            BankTransaction("10", "deposit", bank_account="")


if __name__ == "__main__":
    unittest.main()
