"""Tests for M41 Loans — loan_profile."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m41_loans.loan_profile import LoanProfile


class LoanProfileTests(unittest.TestCase):
    def test_dti_ratio(self) -> None:
        profile = LoanProfile("b1", annual_income="120000", existing_emi="2000")
        self.assertEqual(profile.dti_ratio(), Decimal("0.2000"))

    def test_no_income_returns_none(self) -> None:
        profile = LoanProfile("b1")
        self.assertIsNone(profile.dti_ratio())

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            LoanProfile("")
        with self.assertRaises(ValueError):
            LoanProfile("b1", annual_income="-1")


if __name__ == "__main__":
    unittest.main()
