"""Tests for M05 Product Catalog — product_unit."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m05_catalog.product_unit import ProductUnit, convert_quantity


class ProductUnitTests(unittest.TestCase):
    def test_parse(self) -> None:
        self.assertEqual(ProductUnit.parse(" KG "), ProductUnit.KG)
        with self.assertRaises(ValueError):
            ProductUnit.parse("nope")

    def test_convert_weight(self) -> None:
        self.assertEqual(convert_quantity("1", "kg", "g"), Decimal("1000"))
        self.assertEqual(convert_quantity("500", "g", "kg"), Decimal("0.5"))

    def test_convert_volume(self) -> None:
        self.assertEqual(convert_quantity("1", "litre", "ml"), Decimal("1000"))

    def test_incompatible_conversion_raises(self) -> None:
        with self.assertRaises(ValueError):
            convert_quantity("1", "kg", "piece")

    def test_invalid_quantity_raises(self) -> None:
        with self.assertRaises(ValueError):
            convert_quantity("abc", "kg", "g")


if __name__ == "__main__":
    unittest.main()
