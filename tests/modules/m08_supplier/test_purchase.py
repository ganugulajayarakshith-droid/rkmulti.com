"""Tests for M08 Supplier / Procurement — purchase."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m08_supplier.purchase import Purchase
from modules.m08_supplier.purchase_item import PurchaseItem


class PurchaseTests(unittest.TestCase):
    def test_total(self) -> None:
        purchase = Purchase("pu1", "s1", purchase_order_id="po1", items=[
            PurchaseItem("p1", "5", "20"),
        ])
        self.assertEqual(purchase.total, Decimal("100.00"))

    def test_invalid_ids_raise(self) -> None:
        with self.assertRaises(ValueError):
            Purchase("", "s1")
        with self.assertRaises(ValueError):
            Purchase("pu1", "  ")


if __name__ == "__main__":
    unittest.main()
