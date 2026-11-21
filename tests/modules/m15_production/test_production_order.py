"""Tests for M15 Production — production_order."""

from __future__ import annotations

import unittest

from modules.m15_production.production_order import ProductionOrder


class ProductionOrderTests(unittest.TestCase):
    def test_create(self) -> None:
        order = ProductionOrder("po1", "p1", "100")
        self.assertEqual(order.status, "planned")
        order.set_status("in_progress")
        self.assertEqual(order.status, "in_progress")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductionOrder("po1", "p1", "0")
        with self.assertRaises(ValueError):
            ProductionOrder("po1", "p1", "10", status="nope")


if __name__ == "__main__":
    unittest.main()
