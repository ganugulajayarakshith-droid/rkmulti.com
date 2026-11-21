"""Tests for M34 Loyalty — points_wallet."""

from __future__ import annotations

import unittest

from modules.m34_loyalty.points_wallet import PointsWallet


class PointsWalletTests(unittest.TestCase):
    def test_credit_debit_and_balance(self) -> None:
        wallet = PointsWallet("c1")
        wallet.credit(200, reason="purchase", business_line="veg", order_id="ORD-1")
        wallet.debit(50, reason="redeem", business_line="veg")
        self.assertEqual(wallet.balance, 150)
        self.assertEqual(len(wallet), 2)
        self.assertTrue(wallet.can_redeem(150))

    def test_insufficient_points_raises(self) -> None:
        wallet = PointsWallet("c1", 10)
        with self.assertRaises(ValueError):
            wallet.debit(11, reason="redeem", business_line="veg")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            PointsWallet("")
        with self.assertRaises(ValueError):
            PointsWallet("c1", -1)
        with self.assertRaises(ValueError):
            PointsWallet("c1").credit(0, reason="x", business_line="veg")


if __name__ == "__main__":
    unittest.main()
