"""M14 Payment — payment_gateway.

Purpose
-------
Gateway abstraction (mock) that initiates and captures payments.

Boundary
--------
* Integration seam. No real money movement.

Code → tests/modules/m14_payment/test_payment_gateway.py · 🔒 locked (M14).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Dict, Optional


class PaymentGateway:
    def __init__(self, name: str = "mock_gateway") -> None:
        self.name = name
        self._transactions: Dict[str, Decimal] = {}

    def initiate(self, amount: object, method: str) -> str:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("GW-0001: amount must be >= 0")
        transaction_id = uuid.uuid4().hex
        self._transactions[transaction_id] = value
        return transaction_id

    def capture(self, transaction_id: str, amount: object) -> bool:
        expected = self._transactions.get(transaction_id)
        if expected is None:
            return False
        return expected == Decimal(str(amount))

    def amount_for(self, transaction_id: str) -> Optional[Decimal]:
        return self._transactions.get(transaction_id)
