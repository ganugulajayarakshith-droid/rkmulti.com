"""Tests for M14 Payment — payment_verification."""

from __future__ import annotations

import unittest

from modules.m14_payment.payment_gateway import PaymentGateway
from modules.m14_payment.payment_transaction import PaymentTransaction
from modules.m14_payment.payment_verification import PaymentVerification


class PaymentVerificationTests(unittest.TestCase):
    def test_verify(self) -> None:
        gateway = PaymentGateway()
        txn_id = gateway.initiate("100", "upi")
        txn = PaymentTransaction(txn_id, "pay1", "100")
        self.assertTrue(PaymentVerification(gateway).verify(txn, "100"))
        self.assertFalse(PaymentVerification(gateway).verify(txn, "99"))

    def test_sign_verify(self) -> None:
        sig = PaymentVerification.sign("payload", "key")
        self.assertTrue(PaymentVerification.verify_signature("payload", sig, "key"))
        self.assertFalse(PaymentVerification.verify_signature("other", sig, "key"))


if __name__ == "__main__":
    unittest.main()
