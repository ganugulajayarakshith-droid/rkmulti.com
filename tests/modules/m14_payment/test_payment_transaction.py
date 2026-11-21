"""Tests for M14 Payment — payment_transaction."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m14_payment.payment_transaction import PaymentTransaction


class PaymentTransactionTests(unittest.TestCase):
    def test_create_and_status(self) -> None:
        txn = PaymentTransaction(None, "pay1", "50")
        self.assertEqual(txn.amount, Decimal("50"))
        txn.mark_success()
        self.assertEqual(txn.status, "success")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            PaymentTransaction(None, "pay1", "50", status="nope")


if __name__ == "__main__":
    unittest.main()
