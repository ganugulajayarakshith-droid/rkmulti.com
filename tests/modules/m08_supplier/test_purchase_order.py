"""Tests for M08 Supplier / Procurement — purchase_order."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m08_supplier.purchase_item import PurchaseItem
from modules.m08_supplier.purchase_order import PurchaseOrder


class PurchaseOrderTests(unittest.TestCase):
    def test_total(self) -> None:
        order = PurchaseOrder("po1", "s1", items=[
            PurchaseItem("p1", "2", "50"),
            PurchaseItem("p2", "3", "10"),
        ])
        self.assertEqual(order.total, Decimal("130.00"))

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            PurchaseOrder("po1", "s1", status="nope")

    def test_add_item(self) -> None:
        order = PurchaseOrder("po1", "s1")
        order.add_item(PurchaseItem("p1", "1", "5"))
        self.assertEqual(len(order.items), 1)


if __name__ == "__main__":
    unittest.main()
