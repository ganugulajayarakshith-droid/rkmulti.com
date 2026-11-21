"""Tests for M12 Order Management — order."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m12_order.order import Order
from modules.m12_order.order_item import OrderItem


class OrderTests(unittest.TestCase):
    def test_total(self) -> None:
        order = Order(None, "c1", items=[OrderItem("p1", "2", "10"), OrderItem("p2", "1", "5")])
        self.assertEqual(order.total(), Decimal("25.00"))

    def test_set_status(self) -> None:
        order = Order(None, "c1")
        order.set_status("confirmed")
        self.assertEqual(order.status, "confirmed")

    def test_empty_customer_raises(self) -> None:
        with self.assertRaises(ValueError):
            Order(None, "  ")


if __name__ == "__main__":
    unittest.main()
