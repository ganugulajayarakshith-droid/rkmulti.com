"""Tests for M05 Product Catalog — product_tax."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m05_catalog.product_tax import ProductTax


class ProductTaxTests(unittest.TestCase):
    def test_create(self) -> None:
        tax = ProductTax("t1", "0702", "5", product_id="p1")
        self.assertEqual(tax.tax_rate, Decimal("5"))
        self.assertEqual(tax.hsn_code, "0702")

    def test_negative_rate_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductTax("t1", "0702", "-1")

    def test_to_dict(self) -> None:
        data = ProductTax("t1", "0702", "5").to_dict()
        self.assertEqual(data["tax_rate"], "5")


if __name__ == "__main__":
    unittest.main()
