"""Tests for M08 Supplier / Procurement — purchase_payment."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m08_supplier.purchase_payment import PurchasePayment


class PurchasePaymentTests(unittest.TestCase):
    def test_create(self) -> None:
        payment = PurchasePayment("pay1", "pu1", "s1", "500", method="upi")
        self.assertEqual(payment.amount, Decimal("500"))

    def test_invalid_method_raises(self) -> None:
        with self.assertRaises(ValueError):
            PurchasePayment("pay1", "pu1", "s1", "500", method="nope")

    def test_negative_amount_raises(self) -> None:
        with self.assertRaises(ValueError):
            PurchasePayment("pay1", "pu1", "s1", "-1")


if __name__ == "__main__":
    unittest.main()
