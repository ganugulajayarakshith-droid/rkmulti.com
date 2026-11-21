"""Tests for M56 Nutrition — grocery_link."""

from __future__ import annotations

import unittest

from modules.m56_nutrition.grocery_link import GroceryLink


class GroceryLinkTests(unittest.TestCase):
    def test_to_grocery_list(self) -> None:
        link = GroceryLink()
        link.link("rice", "SKU-RICE")
        link.link("dal", "SKU-DAL")
        items = link.to_grocery_list([{"food_id": "rice", "grams": "500"}, {"food_id": "dal", "grams": "200"}])
        self.assertEqual(items[0], {"sku": "SKU-RICE", "grams": "500"})

    def test_unmapped_raises(self) -> None:
        link = GroceryLink()
        with self.assertRaises(KeyError):
            link.to_grocery_list([{"food_id": "rice", "grams": "100"}])

    def test_empty_sku_raises(self) -> None:
        with self.assertRaises(ValueError):
            GroceryLink().link("rice", " ")


if __name__ == "__main__":
    unittest.main()
