"""Tests for M41 Loans — loan_repayment."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m41_loans.loan_repayment import LoanRepayment


class LoanRepaymentTests(unittest.TestCase):
    def test_repay_and_outstanding(self) -> None:
        repayment = LoanRepayment("1000")
        repayment.repay("300")
        self.assertEqual(repayment.outstanding, Decimal("700"))
        self.assertFalse(repayment.is_closed)
        repayment.repay("700")
        self.assertTrue(repayment.is_closed)

    def test_overpay_raises(self) -> None:
        repayment = LoanRepayment("1000")
        with self.assertRaises(ValueError):
            repayment.repay("1001")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            LoanRepayment("0")
        with self.assertRaises(ValueError):
            LoanRepayment("1000", repaid="-1")


if __name__ == "__main__":
    unittest.main()
