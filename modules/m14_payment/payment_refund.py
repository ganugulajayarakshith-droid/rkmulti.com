"""M14 Payment — payment_refund.

Purpose
-------
A refund against a payment, with reason and status.

Boundary
--------
* Data only. Money uses Decimal.

Code → tests/modules/m14_payment/test_payment_refund.py · 🔒 locked (M14).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_STATUS = {"pending", "completed", "failed"}


class PaymentRefund:
    def __init__(
        self,
        refund_id: Optional[str],
        payment_id: str,
        amount: object,
        *,
        reason: str = "",
        status: str = "pending",
    ) -> None:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("REF-0001: amount must be >= 0")
        if status not in _VALID_STATUS:
            raise ValueError(f"REF-0002: invalid status {status!r}")
        self.refund_id = refund_id or uuid.uuid4().hex
        self.payment_id = payment_id
        self.amount = value
        self.reason = reason
        self.status = status

    def mark_completed(self) -> None:
        self.status = "completed"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "refund_id": self.refund_id,
            "payment_id": self.payment_id,
            "amount": str(self.amount),
            "reason": self.reason,
            "status": self.status,
        }
