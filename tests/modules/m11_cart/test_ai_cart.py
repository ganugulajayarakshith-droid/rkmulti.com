"""Tests for M11 Cart — ai_cart."""

from __future__ import annotations

import unittest

from modules.m11_cart.ai_cart import AICart
from modules.m11_cart.cart_item import CartItem


class AICartTests(unittest.TestCase):
    def test_confirm(self) -> None:
        cart = AICart()
        cart.add_item(CartItem("p1", "1", "10"))
        self.assertFalse(cart.is_confirmed)
        cart.confirm()
        self.assertTrue(cart.is_confirmed)

    def test_total(self) -> None:
        cart = AICart()
        cart.add_item(CartItem("p1", "2", "10"))
        self.assertEqual(cart.total(), 20)


if __name__ == "__main__":
    unittest.main()
