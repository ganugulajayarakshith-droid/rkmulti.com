"""Tests for M14 Payment — payment."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m14_payment.payment import Payment


class PaymentTests(unittest.TestCase):
    def test_create_and_status(self) -> None:
        payment = Payment(None, "100", method="upi")
        self.assertEqual(payment.amount, Decimal("100"))
        payment.mark_success()
        self.assertEqual(payment.status, "success")

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            Payment(None, "-1")
        with self.assertRaises(ValueError):
            Payment(None, "10", method="nope")
        with self.assertRaises(ValueError):
            Payment(None, "10", status="nope")


if __name__ == "__main__":
    unittest.main()
