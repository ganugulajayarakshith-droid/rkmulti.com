"""Tests for M11 Cart — cart_item."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m11_cart.cart_item import CartItem


class CartItemTests(unittest.TestCase):
    def test_amount(self) -> None:
        item = CartItem("p1", "2", "10.5")
        self.assertEqual(item.amount, Decimal("21.00"))

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            CartItem("p1", "-1", "10")


if __name__ == "__main__":
    unittest.main()
