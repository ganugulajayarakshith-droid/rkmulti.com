"""Tests for M41 Loans — loan_application."""

from __future__ import annotations

import unittest

from modules.m41_loans.loan_application import LoanApplication


class LoanApplicationTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        application = LoanApplication("b1", "50000")
        application.submit()
        application.approve()
        application.disburse()
        self.assertEqual(application.status, "disbursed")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            LoanApplication("", "100")
        with self.assertRaises(ValueError):
            LoanApplication("b1", "0")


if __name__ == "__main__":
    unittest.main()
