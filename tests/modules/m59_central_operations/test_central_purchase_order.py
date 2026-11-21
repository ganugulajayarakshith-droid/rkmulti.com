"""Tests for M59 Central Operations — central_purchase_order."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m59_central_operations.central_purchase_order import CentralPurchaseOrder


class CentralPurchaseOrderTests(unittest.TestCase):
    def test_consolidate_requisitions(self) -> None:
        order = CentralPurchaseOrder("PO1", "S1")
        order.add_requisition("B001", "p1", "10")
        order.add_requisition("B002", "p1", "5")
        order.add_requisition("B001", "p2", "3")
        self.assertEqual(order.consolidated_quantities()["p1"], Decimal("15"))
        self.assertEqual(order.total_requisition_quantity(), Decimal("18"))
        self.assertEqual(order.requisition_count(), 3)

    def test_items_from(self) -> None:
        order = CentralPurchaseOrder("PO1", "S1")
        order.add_requisition("B001", "p1", "10")
        order.add_requisition("B002", "p1", "5")
        items = order.items_from({"p1": "20"})
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].quantity, Decimal("15"))
        self.assertEqual(order.to_dict()["total"], "300.00")

    def test_missing_rate_raises(self) -> None:
        order = CentralPurchaseOrder("PO1", "S1")
        order.add_requisition("B001", "p1", "10")
        with self.assertRaises(ValueError):
            order.items_from({})

    def test_non_positive_quantity_raises(self) -> None:
        order = CentralPurchaseOrder("PO1", "S1")
        with self.assertRaises(ValueError):
            order.add_requisition("B001", "p1", "0")

    def test_empty_product_raises(self) -> None:
        order = CentralPurchaseOrder("PO1", "S1")
        with self.assertRaises(ValueError):
            order.add_requisition("B001", "  ", "1")


if __name__ == "__main__":
    unittest.main()
