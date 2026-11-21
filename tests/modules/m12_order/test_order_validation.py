"""Tests for M12 Order Management — order_validation."""

from __future__ import annotations

import unittest

from modules.m09_inventory.inventory_manager import InventoryManager
from modules.m12_order.order import Order
from modules.m12_order.order_item import OrderItem
from modules.m12_order.order_validation import OrderValidation


class OrderValidationTests(unittest.TestCase):
    def test_empty_order_invalid(self) -> None:
        result = OrderValidation().validate(Order(None, "c1"))
        self.assertFalse(result.ok)

    def test_valid_order(self) -> None:
        order = Order(None, "c1", items=[OrderItem("p1", "2", "10")])
        self.assertTrue(OrderValidation().validate(order).ok)

    def test_insufficient_stock(self) -> None:
        inv = InventoryManager()
        inv.set_stock("p1", "1")
        order = Order(None, "c1", items=[OrderItem("p1", "2", "10")])
        result = OrderValidation(inv).validate(order)
        self.assertFalse(result.ok)
        self.assertTrue(any("insufficient stock" in e for e in result.errors))


if __name__ == "__main__":
    unittest.main()
