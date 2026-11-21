"""Tests for M05 Product Catalog — product_variant."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product_variant import ProductVariant


class ProductVariantTests(unittest.TestCase):
    def test_create(self) -> None:
        variant = ProductVariant("v1", "p1", "1kg Pack", attributes={"size": "1kg"})
        self.assertEqual(variant.get_attribute("size"), "1kg")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductVariant("v1", "p1", "  ")

    def test_to_dict(self) -> None:
        data = ProductVariant("v1", "p1", "Large", sku="SKU-1").to_dict()
        self.assertEqual(data["sku"], "SKU-1")


if __name__ == "__main__":
    unittest.main()
