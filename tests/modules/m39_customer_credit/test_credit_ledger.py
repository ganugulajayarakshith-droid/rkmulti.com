"""Tests for M39 Customer Credit — credit_ledger."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m39_customer_credit.credit_ledger import CreditLedger


class CreditLedgerTests(unittest.TestCase):
    def test_credit_and_payment(self) -> None:
        ledger = CreditLedger()
        ledger.record_credit("c1", "500")
        ledger.record_payment("c1", "200")
        self.assertEqual(ledger.balance("c1"), Decimal("300"))
        self.assertEqual(len(ledger.entries("c1")), 2)

    def test_invalid_raises(self) -> None:
        ledger = CreditLedger()
        with self.assertRaises(ValueError):
            ledger.record_credit("", "10")
        with self.assertRaises(ValueError):
            ledger.record_payment("c1", "0")


if __name__ == "__main__":
    unittest.main()
