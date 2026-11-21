"""Tests for M11 Cart — cart."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m11_cart.cart import Cart
from modules.m11_cart.cart_item import CartItem


class CartTests(unittest.TestCase):
    def test_total(self) -> None:
        cart = Cart()
        cart.add_item(CartItem("p1", "2", "10"))
        cart.add_item(CartItem("p2", "3", "5"))
        self.assertEqual(cart.total(), Decimal("35.00"))

    def test_add_item_merges_same_product(self) -> None:
        cart = Cart()
        cart.add_item(CartItem("p1", "2", "10"))
        cart.add_item(CartItem("p1", "3", "10"))
        self.assertEqual(cart.item_count(), 1)
        self.assertEqual(cart.total(), Decimal("50.00"))

    def test_remove_and_clear(self) -> None:
        cart = Cart()
        cart.add_item(CartItem("p1", "1", "5"))
        self.assertTrue(cart.remove_item("p1"))
        self.assertFalse(cart.remove_item("p1"))
        cart.add_item(CartItem("p1", "1", "5"))
        cart.clear()
        self.assertTrue(cart.is_empty)


if __name__ == "__main__":
    unittest.main()
