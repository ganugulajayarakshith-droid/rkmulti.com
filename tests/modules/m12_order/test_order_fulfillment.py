"""Tests for M12 Order Management — order_fulfillment."""

from __future__ import annotations

import unittest

from modules.m12_order.order import Order
from modules.m12_order.order_item import OrderItem
from modules.m12_order.order_fulfillment import OrderFulfillment


class OrderFulfillmentTests(unittest.TestCase):
    def test_fulfill(self) -> None:
        order = Order(None, "c1", items=[OrderItem("p1", "2", "10")])
        fulfillment = OrderFulfillment()
        fulfillment.fulfill(order)
        self.assertTrue(fulfillment.is_fully_fulfilled(order))
        self.assertEqual(order.status, "ready")

    def test_unknown_item_raises(self) -> None:
        order = Order(None, "c1", items=[OrderItem("p1", "2", "10")])
        with self.assertRaises(ValueError):
            OrderFulfillment().fulfill_item(order, "nope")


if __name__ == "__main__":
    unittest.main()
