"""Tests for M08 Supplier / Procurement — purchase_item."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m08_supplier.purchase_item import PurchaseItem


class PurchaseItemTests(unittest.TestCase):
    def test_create_and_amount(self) -> None:
        item = PurchaseItem("p1", "10", "25.5")
        self.assertEqual(item.amount, Decimal("255.00"))

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            PurchaseItem("p1", "-1", "10")

    def test_empty_product_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            PurchaseItem("  ", "1", "10")


if __name__ == "__main__":
    unittest.main()
