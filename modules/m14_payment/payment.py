"""M14 Payment — payment.

Purpose
-------
A payment against an order/invoice with status and reference.

Boundary
--------
* Data only. Money uses Decimal.

Code → tests/modules/m14_payment/test_payment.py · 🔒 locked (M14).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional

from modules.m14_payment.payment_method import PaymentMethod

_VALID_STATUS = {"pending", "success", "failed", "refunded"}


class Payment:
    def __init__(
        self,
        payment_id: Optional[str],
        amount: object,
        *,
        order_id: Optional[str] = None,
        invoice_id: Optional[str] = None,
        method: str = "cash",
        status: str = "pending",
    ) -> None:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("PAY-0001: amount must be >= 0")
        if status not in _VALID_STATUS:
            raise ValueError(f"PAY-0002: invalid status {status!r}")
        self.payment_id = payment_id or uuid.uuid4().hex
        self.amount = value
        self.order_id = order_id
        self.invoice_id = invoice_id
        self.method = PaymentMethod.parse(method).value
        self.status = status

    def mark_success(self) -> None:
        self.status = "success"

    def mark_failed(self) -> None:
        self.status = "failed"

    def mark_refunded(self) -> None:
        self.status = "refunded"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "payment_id": self.payment_id,
            "amount": str(self.amount),
            "order_id": self.order_id,
            "invoice_id": self.invoice_id,
            "method": self.method,
            "status": self.status,
        }
