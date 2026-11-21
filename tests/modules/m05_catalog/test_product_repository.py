"""Tests for M05 Product Catalog — product_repository."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product import Product
from modules.m05_catalog.product_repository import ProductRepository


class ProductRepositoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = ProductRepository()
        self.repo.add(Product("p1", "Tomato", sku="SKU-1", category_id="c1", business_line="veg"))
        self.repo.add(Product("p2", "Potato", sku="SKU-2", category_id="c1", business_line="veg"))
        self.repo.add(Product("p3", "Water Can", category_id="c2", business_line="ro_water"))

    def test_find_by_sku(self) -> None:
        self.assertEqual(self.repo.find_by_sku("SKU-1").product_id, "p1")
        self.assertIsNone(self.repo.find_by_sku("NOPE"))

    def test_find_by_category(self) -> None:
        self.assertEqual(len(self.repo.find_by_category("c1")), 2)

    def test_find_by_business_line(self) -> None:
        self.assertEqual(len(self.repo.find_by_business_line("veg")), 2)
        self.assertEqual(len(self.repo.find_by_business_line("ro_water")), 1)

    def test_find_by_name(self) -> None:
        self.assertEqual(len(self.repo.find_by_name("tom")), 1)

    def test_remove(self) -> None:
        self.assertTrue(self.repo.remove("p1"))
        self.assertFalse(self.repo.remove("p1"))


if __name__ == "__main__":
    unittest.main()
