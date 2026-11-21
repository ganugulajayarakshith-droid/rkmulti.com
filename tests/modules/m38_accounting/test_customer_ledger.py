"""Tests for M38 Accounting — customer_ledger."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.customer_ledger import CustomerLedger


class CustomerLedgerTests(unittest.TestCase):
    def test_sale_and_payment(self) -> None:
        ledger = CustomerLedger()
        ledger.record_sale("c1", "500")
        ledger.record_payment("c1", "200")
        self.assertEqual(ledger.balance("c1"), Decimal("300"))

    def test_invalid_raises(self) -> None:
        ledger = CustomerLedger()
        with self.assertRaises(ValueError):
            ledger.record_sale("", "10")
        with self.assertRaises(ValueError):
            ledger.record_sale("c1", "-1")


if __name__ == "__main__":
    unittest.main()
