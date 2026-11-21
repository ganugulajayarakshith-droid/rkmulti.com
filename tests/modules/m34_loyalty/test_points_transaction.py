"""Tests for M34 Loyalty — points_transaction."""

from __future__ import annotations

import unittest

from modules.m34_loyalty.points_transaction import PointsTransaction


class PointsTransactionTests(unittest.TestCase):
    def test_credit_and_debit_flags(self) -> None:
        credit = PointsTransaction("c1", 100, reason="purchase", business_line="veg")
        debit = PointsTransaction("c1", -50, reason="redeem", business_line="veg")
        self.assertTrue(credit.is_credit)
        self.assertTrue(debit.is_debit)

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            PointsTransaction("", 10, reason="x", business_line="veg")
        with self.assertRaises(ValueError):
            PointsTransaction("c1", 0, reason="x", business_line="veg")
        with self.assertRaises(ValueError):
            PointsTransaction("c1", 10, reason="", business_line="veg")
        with self.assertRaises(ValueError):
            PointsTransaction("c1", 10, reason="x", business_line="unknown")


if __name__ == "__main__":
    unittest.main()
