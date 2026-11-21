"""Tests for M42 Agents — commission_calculator."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m42_agents.commission_calculator import CommissionCalculator
from modules.m42_agents.commission_rule import CommissionRule


class CommissionCalculatorTests(unittest.TestCase):
    def test_calculate_sum(self) -> None:
        calculator = CommissionCalculator([
            CommissionRule("mandi", "percentage", "5", business_line="veg"),
            CommissionRule("loading", "flat", "10"),
        ])
        self.assertEqual(calculator.calculate("veg", "1000"), Decimal("60.00"))

    def test_business_line_filter(self) -> None:
        calculator = CommissionCalculator([
            CommissionRule("veg only", "percentage", "5", business_line="veg"),
        ])
        self.assertEqual(calculator.calculate("fruits", "1000"), Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()
