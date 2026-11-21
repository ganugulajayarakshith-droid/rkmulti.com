"""Tests for M23 Payroll — salary_structure."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m23_payroll.salary_structure import SalaryStructure


class SalaryStructureTests(unittest.TestCase):
    def test_gross(self) -> None:
        structure = SalaryStructure("e1", basic="10000", hra="5000", allowances="2000")
        self.assertEqual(structure.gross, Decimal("17000"))

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            SalaryStructure("e1", basic="-1")


if __name__ == "__main__":
    unittest.main()
