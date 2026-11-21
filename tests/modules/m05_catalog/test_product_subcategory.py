"""Tests for M05 Product Catalog — product_subcategory."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product_subcategory import ProductSubcategory


class ProductSubcategoryTests(unittest.TestCase):
    def test_create(self) -> None:
        sub = ProductSubcategory("s1", "Leafy Greens", "c1")
        self.assertEqual(sub.category_id, "c1")

    def test_empty_category_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductSubcategory("s1", "Leafy", "  ")

    def test_to_dict(self) -> None:
        data = ProductSubcategory("s1", "Leafy", "c1").to_dict()
        self.assertEqual(data["name"], "Leafy")


if __name__ == "__main__":
    unittest.main()
