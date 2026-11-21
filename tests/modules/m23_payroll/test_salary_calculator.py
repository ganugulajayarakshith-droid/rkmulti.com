"""Tests for M23 Payroll — salary_calculator."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m23_payroll.deduction import Deduction
from modules.m23_payroll.incentive import Incentive
from modules.m23_payroll.salary_calculator import SalaryCalculator
from modules.m23_payroll.salary_structure import SalaryStructure


class SalaryCalculatorTests(unittest.TestCase):
    def test_net(self) -> None:
        structure = SalaryStructure("e1", basic="10000", hra="5000")
        result = SalaryCalculator().calculate(
            structure,
            deductions=[Deduction(None, "e1", "500")],
            incentives=[Incentive(None, "e1", "1000")],
        )
        self.assertEqual(result.gross, Decimal("15000"))
        self.assertEqual(result.net, Decimal("15500"))


if __name__ == "__main__":
    unittest.main()
