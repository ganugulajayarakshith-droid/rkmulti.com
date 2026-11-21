"""Tests for M05 Product Catalog — product."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product import Product


class ProductTests(unittest.TestCase):
    def test_create(self) -> None:
        product = Product("p1", "Tomato", unit="kg", business_line="veg")
        self.assertEqual(product.business_line, "veg")

    def test_business_line_normalized(self) -> None:
        product = Product("p1", "Tomato", business_line="RO_WATER")
        self.assertEqual(product.business_line, "ro_water")

    def test_invalid_business_line_raises(self) -> None:
        with self.assertRaises(ValueError):
            Product("p1", "Tomato", business_line="nope")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            Product("p1", "  ")

    def test_to_dict(self) -> None:
        data = Product("p1", "Tomato", sku="VEG-TOM-0001").to_dict()
        self.assertEqual(data["sku"], "VEG-TOM-0001")


if __name__ == "__main__":
    unittest.main()
