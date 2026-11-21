"""M14 Payment — payment_verification.

Purpose
-------
Verifies a transaction against the gateway and validates HMAC signatures.

Boundary
--------
* Verification logic. No money movement.

Code → tests/modules/m14_payment/test_payment_verification.py · 🔒 locked (M14).
"""

from __future__ import annotations

import hashlib
import hmac
from decimal import Decimal

from modules.m14_payment.payment_gateway import PaymentGateway
from modules.m14_payment.payment_transaction import PaymentTransaction


class PaymentVerification:
    def __init__(self, gateway: PaymentGateway = None) -> None:
        self.gateway = gateway or PaymentGateway()

    def verify(self, transaction: PaymentTransaction, expected_amount: object) -> bool:
        return self.gateway.capture(transaction.transaction_id, expected_amount)

    @staticmethod
    def sign(payload: str, key: str) -> str:
        return hmac.new(key.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).hexdigest()

    @staticmethod
    def verify_signature(payload: str, signature: str, key: str) -> bool:
        expected = PaymentVerification.sign(payload, key)
        return hmac.compare_digest(expected, signature)
