"""Tests for M05 Product Catalog — product_price_rule."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m05_catalog.product_price_rule import ProductPriceRule


class ProductPriceRuleTests(unittest.TestCase):
    def test_create(self) -> None:
        rule = ProductPriceRule("r1", "Bulk discount", "percent_discount", "5")
        self.assertEqual(rule.adjustment, Decimal("5"))

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductPriceRule("r1", "X", "nope", "5")

    def test_condition_preserved(self) -> None:
        rule = ProductPriceRule("r1", "X", "floor", "10", condition={"min_qty": "5"})
        self.assertEqual(rule.condition, {"min_qty": "5"})


if __name__ == "__main__":
    unittest.main()
