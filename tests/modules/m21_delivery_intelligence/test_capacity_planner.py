"""Tests for M21 Delivery Intelligence — capacity_planner."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m21_delivery_intelligence.capacity_planner import CapacityPlanner


class CapacityPlannerTests(unittest.TestCase):
    def test_load(self) -> None:
        planner = CapacityPlanner("100")
        planner.load("60")
        self.assertEqual(planner.remaining(), Decimal("40"))
        self.assertEqual(planner.utilization_percent(), Decimal("60"))

    def test_exceeds_capacity_raises(self) -> None:
        planner = CapacityPlanner("100")
        with self.assertRaises(ValueError):
            planner.load("150")


if __name__ == "__main__":
    unittest.main()
