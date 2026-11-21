"""Tests for M12 Order Management — order_item."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m12_order.order_item import OrderItem


class OrderItemTests(unittest.TestCase):
    def test_amount(self) -> None:
        item = OrderItem("p1", "3", "12")
        self.assertEqual(item.amount, Decimal("36.00"))

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            OrderItem("p1", "-1", "10")


if __name__ == "__main__":
    unittest.main()
