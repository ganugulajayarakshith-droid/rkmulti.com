"""Tests for M40 Tax — input_tax_credit."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m40_tax_compliance.input_tax_credit import InputTaxCredit


class InputTaxCreditTests(unittest.TestCase):
    def test_claim_and_utilize(self) -> None:
        itc = InputTaxCredit()
        itc.claim("1000")
        itc.utilize("300")
        self.assertEqual(itc.available, Decimal("700"))

    def test_over_utilize_raises(self) -> None:
        itc = InputTaxCredit()
        itc.claim("100")
        with self.assertRaises(ValueError):
            itc.utilize("101")


if __name__ == "__main__":
    unittest.main()
