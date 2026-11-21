"""Tests for M09 Inventory — stock_audit."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.inventory_manager import InventoryManager
from modules.m09_inventory.stock_audit import StockAudit


class StockAuditTests(unittest.TestCase):
    def test_variance(self) -> None:
        inv = InventoryManager()
        inv.set_stock("p1", "10")
        audit = StockAudit(inv)
        result = audit.record_count("p1", "8")
        self.assertEqual(result.variance, Decimal("-2"))
        self.assertTrue(result.has_discrepancy)

    def test_discrepancies(self) -> None:
        inv = InventoryManager()
        inv.set_stock("p1", "10")
        inv.set_stock("p2", "5")
        audit = StockAudit(inv)
        audit.record_count("p1", "10")  # no discrepancy
        audit.record_count("p2", "7")  # discrepancy
        self.assertEqual(len(audit.discrepancies()), 1)

    def test_negative_count_raises(self) -> None:
        audit = StockAudit()
        with self.assertRaises(ValueError):
            audit.record_count("p1", "-1")


if __name__ == "__main__":
    unittest.main()
