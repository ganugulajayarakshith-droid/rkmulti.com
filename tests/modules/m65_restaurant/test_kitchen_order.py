"""Tests for M65 Restaurant — kitchen_order (KOT)."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m65_restaurant.kitchen_order import KitchenOrder, KotItem


class KitchenOrderTests(unittest.TestCase):
    def test_items_and_amount(self) -> None:
        kot = KitchenOrder("k1", "r1", items=[KotItem("m1", "Biryani", "2", "250")])
        self.assertEqual(kot.item_count, 1)
        self.assertEqual(kot.items[0].amount, Decimal("500.00"))
        self.assertEqual(kot.status, "new")
        self.assertTrue(kot.is_active)

    def test_advance_flow(self) -> None:
        kot = KitchenOrder("k1", "r1")
        for expected in ["accepted", "preparing", "ready", "out_for_delivery", "delivered"]:
            kot.advance()
            self.assertEqual(kot.status, expected)
        self.assertFalse(kot.is_active)

    def test_advance_beyond_delivered_raises(self) -> None:
        kot = KitchenOrder("k1", "r1", status="delivered")
        with self.assertRaises(ValueError):
            kot.advance()

    def test_empty_restaurant_raises(self) -> None:
        with self.assertRaises(ValueError):
            KitchenOrder("k1", "  ")

    def test_quantity_must_be_positive(self) -> None:
        with self.assertRaises(ValueError):
            KotItem("m1", "Biryani", "0", "250")

    def test_to_dict(self) -> None:
        kot = KitchenOrder("k1", "r1", items=[KotItem("m1", "Biryani", "1", "250")])
        data = kot.to_dict()
        self.assertEqual(data["kot_id"], "k1")
        self.assertEqual(data["restaurant_id"], "r1")
        self.assertEqual(data["status"], "new")
        self.assertTrue(data["is_active"])
        self.assertEqual(data["items"][0]["amount"], "250.00")


if __name__ == "__main__":
    unittest.main()
