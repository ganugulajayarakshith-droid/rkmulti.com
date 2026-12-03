"""Tests for M65 Restaurant — menu_item."""

from __future__ import annotations

import unittest

from modules.m65_restaurant.menu_item import MenuItem


class MenuItemTests(unittest.TestCase):
    def test_to_dict(self) -> None:
        item = MenuItem("m1", "r1", "Paneer Tikka", "249.50", category="Starters")
        self.assertEqual(
            item.to_dict(),
            {
                "item_id": "m1",
                "restaurant_id": "r1",
                "name": "Paneer Tikka",
                "price": "249.50",
                "category": "Starters",
                "is_veg": True,
                "is_available": True,
            },
        )

    def test_integer_price_is_quantized(self) -> None:
        self.assertEqual(MenuItem("m1", "r1", "Rice", "100").to_dict()["price"], "100.00")

    def test_negative_price_raises(self) -> None:
        with self.assertRaises(ValueError):
            MenuItem("m1", "r1", "Rice", "-1")

    def test_empty_item_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            MenuItem("  ", "r1", "Rice", "10")

    def test_empty_restaurant_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            MenuItem("m1", "  ", "Rice", "10")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            MenuItem("m1", "r1", "  ", "10")


if __name__ == "__main__":
    unittest.main()
