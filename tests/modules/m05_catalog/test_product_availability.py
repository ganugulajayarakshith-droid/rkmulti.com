"""Tests for M05 Product Catalog — product_availability."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m05_catalog.product_availability import ProductAvailability


class ProductAvailabilityTests(unittest.TestCase):
    def test_create(self) -> None:
        avail = ProductAvailability("p1", quantity_on_hand="10")
        self.assertEqual(avail.quantity_on_hand, Decimal("10"))

    def test_below_restock_level(self) -> None:
        avail = ProductAvailability("p1", quantity_on_hand="5", restock_level="10")
        self.assertTrue(avail.below_restock_level)

    def test_negative_quantity_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductAvailability("p1", quantity_on_hand="-1")

    def test_to_dict(self) -> None:
        data = ProductAvailability("p1", quantity_on_hand="3").to_dict()
        self.assertEqual(data["quantity_on_hand"], "3")


if __name__ == "__main__":
    unittest.main()
