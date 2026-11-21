"""Tests for M09 Inventory — inventory_manager."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.inventory_manager import InventoryManager


class InventoryManagerTests(unittest.TestCase):
    def test_add_remove(self) -> None:
        inv = InventoryManager()
        inv.set_stock("p1", "10")
        self.assertEqual(inv.add_stock("p1", "5"), Decimal("15"))
        self.assertEqual(inv.remove_stock("p1", "3"), Decimal("12"))

    def test_remove_insufficient_raises(self) -> None:
        inv = InventoryManager()
        inv.set_stock("p1", "2")
        with self.assertRaises(ValueError):
            inv.remove_stock("p1", "3")

    def test_adjust(self) -> None:
        inv = InventoryManager()
        inv.set_stock("p1", "10")
        self.assertEqual(inv.adjust("p1", "-4"), Decimal("6"))
        with self.assertRaises(ValueError):
            inv.adjust("p1", "-100")

    def test_is_available(self) -> None:
        inv = InventoryManager()
        inv.set_stock("p1", "5")
        self.assertTrue(inv.is_available("p1", "5"))
        self.assertFalse(inv.is_available("p1", "6"))

    def test_get_level_default_zero(self) -> None:
        self.assertEqual(InventoryManager().get_level("missing"), Decimal("0"))


if __name__ == "__main__":
    unittest.main()
