"""Tests for M41 Loans — loan_provider."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m41_loans.loan_provider import LoanProvider


class LoanProviderTests(unittest.TestCase):
    def test_create(self) -> None:
        provider = LoanProvider("HDFC", interest_rate="11.5", max_amount="500000", processing_fee="1000")
        self.assertEqual(provider.interest_rate, Decimal("11.5"))
        self.assertEqual(provider.max_amount, Decimal("500000"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            LoanProvider("", interest_rate="10", max_amount="100")
        with self.assertRaises(ValueError):
            LoanProvider("x", interest_rate="10", max_amount="0")


if __name__ == "__main__":
    unittest.main()
