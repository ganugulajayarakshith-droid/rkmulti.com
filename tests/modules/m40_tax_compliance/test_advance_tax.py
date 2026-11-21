"""Tests for M40 Tax — advance_tax."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m40_tax_compliance.advance_tax import AdvanceTax


class AdvanceTaxTests(unittest.TestCase):
    def test_totals(self) -> None:
        tax = AdvanceTax()
        first = tax.add_installment("Q1", dt.date(2024, 6, 15), "10000")
        tax.add_installment("Q2", dt.date(2024, 9, 15), "10000")
        first.mark_paid()
        self.assertEqual(tax.total_due, Decimal("20000"))
        self.assertEqual(tax.total_paid, Decimal("10000"))
        self.assertEqual(tax.balance_due, Decimal("10000"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            AdvanceTax().add_installment("Q1", dt.date(2024, 6, 15), "0")


if __name__ == "__main__":
    unittest.main()
