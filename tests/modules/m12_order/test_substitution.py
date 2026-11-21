"""Tests for M12 Order Management — substitution."""

from __future__ import annotations

import unittest

from modules.m12_order.order import Order
from modules.m12_order.order_item import OrderItem
from modules.m12_order.substitution import Substitution


class SubstitutionTests(unittest.TestCase):
    def test_substitute(self) -> None:
        order = Order(None, "c1", items=[OrderItem("p1", "2", "10")])
        sub = Substitution()
        sub.substitute(order, "p1", OrderItem("p2", "2", "12"))
        self.assertEqual(order.items[0].product_id, "p2")

    def test_missing_product_raises(self) -> None:
        order = Order(None, "c1", items=[OrderItem("p1", "2", "10")])
        with self.assertRaises(ValueError):
            Substitution().substitute(order, "nope", OrderItem("p2", "1", "1"))


if __name__ == "__main__":
    unittest.main()
