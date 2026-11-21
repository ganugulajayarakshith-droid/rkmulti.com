"""Tests for M11 Cart — recurring_cart."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m11_cart.cart_item import CartItem
from modules.m11_cart.recurring_cart import RecurringCart


class RecurringCartTests(unittest.TestCase):
    def test_total(self) -> None:
        cart = RecurringCart(None, "c1", items=[CartItem("p1", "2", "10")])
        self.assertEqual(cart.total(), Decimal("20.00"))

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            RecurringCart(None, "  ")
        with self.assertRaises(ValueError):
            RecurringCart(None, "c1", interval_days=0)


if __name__ == "__main__":
    unittest.main()
