"""Tests for M41 Loans — loan_document."""

from __future__ import annotations

import unittest

from modules.m41_loans.loan_document import LoanDocument


class LoanDocumentTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        document = LoanDocument("pan_card")
        self.assertEqual(document.status, "pending")
        document.verify()
        self.assertEqual(document.status, "verified")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            LoanDocument("")
        with self.assertRaises(ValueError):
            LoanDocument("pan_card", status="bogus")


if __name__ == "__main__":
    unittest.main()
