"""Tests for M31 Personal Commerce Brain — consumption_cycle."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m31_commerce_brain.consumption_cycle import (
    ConsumptionCycle,
    ConsumptionCycleCatalog,
)


class ConsumptionCycleTests(unittest.TestCase):
    def test_daily_consumption_and_days_to_consume(self) -> None:
        cycle = ConsumptionCycle("rice", "kirana", "kg", "5", 28)
        self.assertEqual(cycle.daily_consumption, Decimal("5") / Decimal("28"))
        self.assertEqual(cycle.days_to_consume("2.5"), Decimal("14.0"))
        self.assertEqual(cycle.days_to_consume("0"), Decimal("0"))

    def test_next_due_date(self) -> None:
        cycle = ConsumptionCycle("water", "ro_water", "can", "2", 7)
        self.assertEqual(cycle.next_due_date(dt.date(2024, 1, 1), "2"), dt.date(2024, 1, 8))
        self.assertEqual(cycle.next_due_date(dt.date(2024, 1, 1), None), dt.date(2024, 1, 8))

    def test_catalog_defaults(self) -> None:
        catalog = ConsumptionCycleCatalog()
        self.assertEqual(catalog.get("rice").cycle_days, 28)
        self.assertEqual(catalog.get("water").cycle_days, 7)
        self.assertEqual(catalog.get("laundry").cycle_days, 10)
        self.assertEqual(catalog.get("vegetables").cycle_days, 4)
        self.assertIsNone(catalog.get("unknown"))

    def test_invalid_input_raises(self) -> None:
        with self.assertRaises(ValueError):
            ConsumptionCycle("", "kirana", "kg", "5", 28)
        with self.assertRaises(ValueError):
            ConsumptionCycle("rice", "kirana", "kg", "5", 0)
        with self.assertRaises(ValueError):
            ConsumptionCycle("rice", "kirana", "kg", "0", 28)
        with self.assertRaises(ValueError):
            ConsumptionCycle("rice", "kirana", "kg", "5", 28).days_to_consume("-1")


if __name__ == "__main__":
    unittest.main()
