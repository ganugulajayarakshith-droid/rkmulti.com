"""Tests for M14 Payment — payment_refund."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m14_payment.payment_refund import PaymentRefund


class PaymentRefundTests(unittest.TestCase):
    def test_create_and_complete(self) -> None:
        refund = PaymentRefund(None, "pay1", "25", reason="return")
        self.assertEqual(refund.amount, Decimal("25"))
        refund.mark_completed()
        self.assertEqual(refund.status, "completed")

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            PaymentRefund(None, "pay1", "-1")


if __name__ == "__main__":
    unittest.main()
