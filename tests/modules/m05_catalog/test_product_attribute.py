"""Tests for M05 Product Catalog — product_attribute."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product_attribute import ProductAttribute


class ProductAttributeTests(unittest.TestCase):
    def test_create(self) -> None:
        attr = ProductAttribute("a1", "p1", "Origin", "Andhra")
        self.assertEqual(attr.key, "origin")

    def test_empty_key_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductAttribute("a1", "p1", "  ", "x")

    def test_to_dict(self) -> None:
        data = ProductAttribute("a1", "p1", "brand", "X", variant_id="v1").to_dict()
        self.assertEqual(data["variant_id"], "v1")


if __name__ == "__main__":
    unittest.main()
