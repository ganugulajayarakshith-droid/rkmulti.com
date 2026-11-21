"""Tests for M24 Vehicle — fuel_expense."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m24_vehicle.fuel_expense import FuelExpense


class FuelExpenseTests(unittest.TestCase):
    def test_cost_per_litre(self) -> None:
        expense = FuelExpense(None, "v1", "1000", litres="10")
        self.assertEqual(expense.cost_per_litre(), Decimal("100.00"))

    def test_no_litres(self) -> None:
        self.assertIsNone(FuelExpense(None, "v1", "1000").cost_per_litre())


if __name__ == "__main__":
    unittest.main()
