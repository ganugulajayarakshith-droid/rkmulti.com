"""Tests for M05 Product Catalog — product_search."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product import Product
from modules.m05_catalog.product_repository import ProductRepository
from modules.m05_catalog.product_search import ProductSearch


class ProductSearchTests(unittest.TestCase):
    def setUp(self) -> None:
        repo = ProductRepository()
        repo.add(Product("p1", "Tomato", category_id="c1", business_line="veg"))
        repo.add(Product("p2", "Potato", category_id="c1", business_line="veg"))
        repo.add(Product("p3", "Water Can", category_id="c2", business_line="ro_water"))
        self.search = ProductSearch(repo)

    def test_search_by_name(self) -> None:
        self.assertEqual(len(self.search.search("tom")), 1)

    def test_search_empty_returns_all(self) -> None:
        self.assertEqual(len(self.search.search("")), 3)

    def test_search_filtered_by_business_line(self) -> None:
        results = self.search.search("", business_line="veg")
        self.assertEqual(len(results), 2)

    def test_by_sku(self) -> None:
        self.assertIsNone(self.search.by_sku("NOPE"))


if __name__ == "__main__":
    unittest.main()
