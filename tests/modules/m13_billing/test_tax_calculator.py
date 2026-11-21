"""Tests for M13 Billing — tax_calculator."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m13_billing.tax_calculator import TaxCalculator


class TaxCalculatorTests(unittest.TestCase):
    def test_intrastate(self) -> None:
        calc = TaxCalculator()
        breakdown = calc.calculate("100")
        self.assertEqual(breakdown.cgst, Decimal("9.00"))
        self.assertEqual(breakdown.sgst, Decimal("9.00"))
        self.assertEqual(breakdown.total_tax, Decimal("18.00"))

    def test_interstate(self) -> None:
        calc = TaxCalculator()
        breakdown = calc.calculate("100", interstate=True)
        self.assertEqual(breakdown.igst, Decimal("18.00"))
        self.assertEqual(breakdown.cgst, Decimal("0"))

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            TaxCalculator().calculate("-1")


if __name__ == "__main__":
    unittest.main()
