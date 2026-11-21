"""Tests for M05 Product Catalog — product_sku."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product_sku import generate_sku, validate_sku


class ProductSkuTests(unittest.TestCase):
    def test_generate_sku(self) -> None:
        sku = generate_sku("veg", "tom", 7)
        self.assertEqual(sku, "VEG-TOM-0007")

    def test_validate_sku(self) -> None:
        self.assertTrue(validate_sku("VEG-TOM-0007"))
        self.assertFalse(validate_sku("a"))  # too short
        self.assertFalse(validate_sku("has spaces"))

    def test_generate_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            generate_sku("", "tom", 1)
        with self.assertRaises(ValueError):
            generate_sku("veg", "tom", -1)


if __name__ == "__main__":
    unittest.main()
