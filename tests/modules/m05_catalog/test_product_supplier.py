"""Tests for M05 Product Catalog — product_supplier."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m05_catalog.product_supplier import ProductSupplier


class ProductSupplierTests(unittest.TestCase):
    def test_create(self) -> None:
        link = ProductSupplier("p1", "s1", cost_price="25.50", is_primary=True)
        self.assertEqual(link.cost_price, Decimal("25.50"))
        self.assertTrue(link.is_primary)

    def test_invalid_ids_raise(self) -> None:
        with self.assertRaises(ValueError):
            ProductSupplier("", "s1")
        with self.assertRaises(ValueError):
            ProductSupplier("p1", "  ")

    def test_to_dict(self) -> None:
        data = ProductSupplier("p1", "s1", cost_price="10").to_dict()
        self.assertEqual(data["cost_price"], "10")


if __name__ == "__main__":
    unittest.main()
