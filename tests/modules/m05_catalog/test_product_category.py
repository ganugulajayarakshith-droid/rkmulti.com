"""Tests for M05 Product Catalog — product_category."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product_category import ProductCategory


class ProductCategoryTests(unittest.TestCase):
    def test_create(self) -> None:
        category = ProductCategory("c1", "Vegetables", business_line="veg")
        self.assertEqual(category.business_line, "veg")

    def test_parent_id(self) -> None:
        category = ProductCategory("c2", "Leafy", parent_id="c1")
        self.assertEqual(category.parent_id, "c1")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductCategory("c1", "  ")

    def test_to_dict(self) -> None:
        data = ProductCategory("c1", "Vegetables", business_line="veg").to_dict()
        self.assertEqual(data["name"], "Vegetables")


if __name__ == "__main__":
    unittest.main()
