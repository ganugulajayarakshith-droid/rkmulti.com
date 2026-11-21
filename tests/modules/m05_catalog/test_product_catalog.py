"""Tests for M05 Product Catalog — product_catalog."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product import Product
from modules.m05_catalog.product_catalog import ProductCatalog


class ProductCatalogTests(unittest.TestCase):
    def setUp(self) -> None:
        self.catalog = ProductCatalog("cat1", "Veg Catalog")
        self.catalog.add_many([Product("p1", "Tomato"), Product("p2", "Potato")])

    def test_add_and_get(self) -> None:
        self.assertEqual(self.catalog.get("p1").name, "Tomato")

    def test_remove(self) -> None:
        self.assertTrue(self.catalog.remove("p1"))
        self.assertFalse(self.catalog.remove("p1"))

    def test_len_and_ids(self) -> None:
        self.assertEqual(len(self.catalog), 2)
        self.assertEqual(sorted(self.catalog.product_ids()), ["p1", "p2"])

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductCatalog("cat1", "  ")


if __name__ == "__main__":
    unittest.main()
