"""Tests for M44 Reconciliation — payment_bank_match."""

from __future__ import annotations

import unittest

from modules.m44_reconciliation.payment_bank_match import PaymentBankMatch


class PaymentBankMatchTests(unittest.TestCase):
    def test_match(self) -> None:
        payments = [
            {"reference": "P1", "amount": "100"},
            {"reference": "P2", "amount": "200"},
        ]
        bank = [
            {"reference": "P1", "amount": "100"},
            {"reference": "P3", "amount": "50"},
        ]
        result = PaymentBankMatch().match(payments, bank)
        self.assertEqual(len(result["matched"]), 1)
        self.assertEqual([p["reference"] for p in result["unmatched_payments"]], ["P2"])
        self.assertEqual([t["reference"] for t in result["unmatched_bank"]], ["P3"])


if __name__ == "__main__":
    unittest.main()
