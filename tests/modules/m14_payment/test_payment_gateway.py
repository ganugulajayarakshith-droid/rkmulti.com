"""Tests for M14 Payment — payment_gateway."""

from __future__ import annotations

import unittest

from modules.m14_payment.payment_gateway import PaymentGateway


class PaymentGatewayTests(unittest.TestCase):
    def test_initiate_and_capture(self) -> None:
        gateway = PaymentGateway()
        txn = gateway.initiate("100", "upi")
        self.assertTrue(gateway.capture(txn, "100"))
        self.assertFalse(gateway.capture(txn, "99"))

    def test_capture_unknown_returns_false(self) -> None:
        self.assertFalse(PaymentGateway().capture("nope", "1"))


if __name__ == "__main__":
    unittest.main()
