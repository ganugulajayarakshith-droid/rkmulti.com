"""M43 Approval — approval_request.

Purpose
-------
An approval request with subject, amount, requester, and approve/reject
transitions.

Boundary
--------
* Request data + status transitions only.

Code → tests/modules/m43_rules_approval/test_approval_request.py · 🔒 locked (M43).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_STATUSES = {"pending", "approved", "rejected"}


class ApprovalRequest:
    """A single approval request."""

    def __init__(
        self,
        subject: str,
        amount: object,
        *,
        requester_id: Optional[str] = None,
        status: str = "pending",
        request_id: Optional[str] = None,
    ) -> None:
        if not subject.strip():
            raise ValueError("APR-0001: subject cannot be empty")
        amount_dec = self._dec(amount)
        if amount_dec < 0:
            raise ValueError("APR-0002: amount cannot be negative")
        if status not in _STATUSES:
            raise ValueError(f"APR-0003: invalid status {status!r}")
        self.request_id = request_id or uuid.uuid4().hex
        self.subject = subject.strip()
        self.amount = amount_dec
        self.requester_id = requester_id
        self.status = status
        self.approver_id: Optional[str] = None
        self.note = ""
        self.decided_at: Optional[dt.datetime] = None

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"APR-0004: invalid decimal {value!r}") from exc

    def approve(self, approver_id: str, note: str = "") -> None:
        self.status = "approved"
        self.approver_id = approver_id
        self.note = note
        self.decided_at = dt.datetime.now(dt.timezone.utc)

    def reject(self, approver_id: str, note: str = "") -> None:
        self.status = "rejected"
        self.approver_id = approver_id
        self.note = note
        self.decided_at = dt.datetime.now(dt.timezone.utc)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "request_id": self.request_id,
            "subject": self.subject,
            "amount": str(self.amount),
            "requester_id": self.requester_id,
            "status": self.status,
            "approver_id": self.approver_id,
            "note": self.note,
            "decided_at": self.decided_at.isoformat() if self.decided_at else None,
        }
