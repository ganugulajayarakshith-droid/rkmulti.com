"""Tests for M38 Accounting — supplier_ledger."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.supplier_ledger import SupplierLedger


class SupplierLedgerTests(unittest.TestCase):
    def test_purchase_and_payment(self) -> None:
        ledger = SupplierLedger()
        ledger.record_purchase("s1", "1000")
        ledger.record_payment("s1", "400")
        self.assertEqual(ledger.balance("s1"), Decimal("600"))

    def test_invalid_raises(self) -> None:
        ledger = SupplierLedger()
        with self.assertRaises(ValueError):
            ledger.record_purchase("", "10")
        with self.assertRaises(ValueError):
            ledger.record_purchase("s1", "0")


if __name__ == "__main__":
    unittest.main()
