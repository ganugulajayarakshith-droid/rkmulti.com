"""M52 Support — refund_request.

Purpose
-------
Refund request for an order with amount, reason and approval workflow.

Boundary
--------
* Refund request + status only. Money movement lives in M14.

Code → tests/modules/m52_support/test_refund_request.py · 🔒 locked (M52).
"""

from __future__ import annotations

import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict

_STATUSES = {"pending", "approved", "rejected", "processed"}


class RefundRequest:
    """A refund request for an order."""

    def __init__(self, order_id: str, amount: object, reason: str) -> None:
        if not order_id.strip():
            raise ValueError("RFR-0001: order_id cannot be empty")
        if not reason.strip():
            raise ValueError("RFR-0002: reason cannot be empty")
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("RFR-0003: amount must be positive")
        self.refund_id = uuid.uuid4().hex
        self.order_id = order_id.strip()
        self.amount = amount_dec
        self.reason = reason.strip()
        self.status = "pending"

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"RFR-0004: invalid decimal {value!r}") from exc

    def approve(self) -> None:
        self.status = "approved"

    def reject(self) -> None:
        self.status = "rejected"

    def process(self) -> None:
        if self.status != "approved":
            raise ValueError("RFR-0005: only approved refunds can be processed")
        self.status = "processed"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "refund_id": self.refund_id,
            "order_id": self.order_id,
            "amount": str(self.amount),
            "reason": self.reason,
            "status": self.status,
        }
