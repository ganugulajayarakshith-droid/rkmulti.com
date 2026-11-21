"""Tests for M59 Central Operations — central_purchase."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m08_supplier.purchase_item import PurchaseItem
from modules.m59_central_operations.central_purchase import CentralPurchase


class CentralPurchaseTests(unittest.TestCase):
    def test_allocate_within_purchase(self) -> None:
        purchase = CentralPurchase("CP1", "S1")
        purchase.add_item(PurchaseItem("p1", "100", "10"))
        purchase.allocate("p1", "B001", "60")
        purchase.allocate("p1", "B002", "40")
        self.assertEqual(purchase.allocated_quantity("p1"), Decimal("100"))
        self.assertEqual(purchase.unallocated_quantity("p1"), Decimal("0"))

    def test_allocation_exceeds_raises(self) -> None:
        purchase = CentralPurchase("CP1", "S1")
        purchase.add_item(PurchaseItem("p1", "10", "10"))
        with self.assertRaises(ValueError):
            purchase.allocate("p1", "B001", "11")

    def test_non_positive_quantity_raises(self) -> None:
        purchase = CentralPurchase("CP1", "S1")
        purchase.add_item(PurchaseItem("p1", "10", "10"))
        with self.assertRaises(ValueError):
            purchase.allocate("p1", "B001", "0")

    def test_empty_branch_raises(self) -> None:
        purchase = CentralPurchase("CP1", "S1")
        purchase.add_item(PurchaseItem("p1", "10", "10"))
        with self.assertRaises(ValueError):
            purchase.allocate("p1", "  ", "1")

    def test_total(self) -> None:
        purchase = CentralPurchase("CP1", "S1")
        purchase.add_item(PurchaseItem("p1", "10", "10"))
        purchase.add_item(PurchaseItem("p2", "2", "50"))
        self.assertEqual(purchase.total, Decimal("200.00"))

    def test_allocation_for(self) -> None:
        purchase = CentralPurchase("CP1", "S1")
        purchase.add_item(PurchaseItem("p1", "100", "10"))
        purchase.allocate("p1", "B001", "60")
        self.assertEqual(purchase.allocation_for("p1")["B001"], Decimal("60"))


if __name__ == "__main__":
    unittest.main()
