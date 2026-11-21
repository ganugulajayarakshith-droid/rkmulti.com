"""M14 Payment — payment_transaction.

Purpose
-------
A gateway transaction linked to a payment, with status.

Boundary
--------
* Data only. Money uses Decimal.

Code → tests/modules/m14_payment/test_payment_transaction.py · 🔒 locked (M14).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_STATUS = {"pending", "success", "failed"}


class PaymentTransaction:
    def __init__(
        self,
        transaction_id: Optional[str],
        payment_id: str,
        amount: object,
        *,
        gateway: str = "",
        status: str = "pending",
    ) -> None:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("TXN-0001: amount must be >= 0")
        if status not in _VALID_STATUS:
            raise ValueError(f"TXN-0002: invalid status {status!r}")
        self.transaction_id = transaction_id or uuid.uuid4().hex
        self.payment_id = payment_id
        self.amount = value
        self.gateway = gateway
        self.status = status

    def mark_success(self) -> None:
        self.status = "success"

    def mark_failed(self) -> None:
        self.status = "failed"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "transaction_id": self.transaction_id,
            "payment_id": self.payment_id,
            "amount": str(self.amount),
            "gateway": self.gateway,
            "status": self.status,
        }
