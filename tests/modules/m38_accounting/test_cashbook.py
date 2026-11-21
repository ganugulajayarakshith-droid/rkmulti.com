"""Tests for M38 Accounting — cashbook."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.cashbook import Cashbook


class CashbookTests(unittest.TestCase):
    def test_balance(self) -> None:
        cashbook = Cashbook()
        cashbook.record_receipt("1000", business_line="veg")
        cashbook.record_payment("300", business_line="veg")
        self.assertEqual(cashbook.receipts_total, Decimal("1000"))
        self.assertEqual(cashbook.payments_total, Decimal("300"))
        self.assertEqual(cashbook.balance, Decimal("700"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Cashbook().record_receipt("0")
        with self.assertRaises(ValueError):
            Cashbook().record_payment("-5")


if __name__ == "__main__":
    unittest.main()
