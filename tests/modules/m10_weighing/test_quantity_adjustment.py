"""Tests for M10 Weighing — quantity_adjustment."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m10_weighing.quantity_adjustment import QuantityAdjustment


class QuantityAdjustmentTests(unittest.TestCase):
    def test_adjust(self) -> None:
        adj = QuantityAdjustment()
        rec = adj.adjust("item1", "2.0", "2.2")
        self.assertEqual(rec.delta, Decimal("0.2"))
        self.assertEqual(adj.delta_for("item1"), Decimal("0.2"))


if __name__ == "__main__":
    unittest.main()
