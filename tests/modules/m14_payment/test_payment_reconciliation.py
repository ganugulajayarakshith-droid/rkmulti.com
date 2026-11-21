"""Tests for M14 Payment — payment_reconciliation."""

from __future__ import annotations

import unittest

from modules.m14_payment.payment_reconciliation import PaymentReconciliation


class PaymentReconciliationTests(unittest.TestCase):
    def test_record_and_match(self) -> None:
        recon = PaymentReconciliation()
        rec = recon.record("p1", "100", "100")
        self.assertTrue(rec.is_matched)
        self.assertTrue(recon.is_reconciled("p1"))

    def test_discrepancies(self) -> None:
        recon = PaymentReconciliation()
        recon.record("p1", "100", "100")
        recon.record("p2", "100", "90")
        self.assertEqual(len(recon.discrepancies()), 1)


if __name__ == "__main__":
    unittest.main()
