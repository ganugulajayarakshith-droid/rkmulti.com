"""Tests for M14 Payment — payment_method."""

from __future__ import annotations

import unittest

from modules.m14_payment.payment_method import PaymentMethod


class PaymentMethodTests(unittest.TestCase):
    def test_parse(self) -> None:
        self.assertEqual(PaymentMethod.parse(" UPI "), PaymentMethod.UPI)
        with self.assertRaises(ValueError):
            PaymentMethod.parse("nope")

    def test_all_values(self) -> None:
        self.assertIn("cash", PaymentMethod.all_values())
        self.assertIn("cod", PaymentMethod.all_values())
        self.assertIn("upi", PaymentMethod.all_values())


if __name__ == "__main__":
    unittest.main()
