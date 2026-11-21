"""Tests for M15 Production — process_cost."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m15_production.process_cost import ProcessCost


class ProcessCostTests(unittest.TestCase):
    def test_total_and_per_unit(self) -> None:
        cost = ProcessCost("b1")
        cost.set_material_cost("100")
        cost.set_labour_cost("50")
        cost.set_overhead_cost("25")
        self.assertEqual(cost.total_cost, Decimal("175"))
        self.assertEqual(cost.cost_per_unit("10"), Decimal("17.5"))

    def test_invalid_output_raises(self) -> None:
        cost = ProcessCost("b1")
        with self.assertRaises(ValueError):
            cost.cost_per_unit("0")


if __name__ == "__main__":
    unittest.main()
