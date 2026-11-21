"""M52 Support — return_request.

Purpose
-------
Return request for an order item with reason and approval status.

Boundary
--------
* Return request + status only. Stock movement lives in M09.

Code → tests/modules/m52_support/test_return_request.py · 🔒 locked (M52).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict

_STATUSES = {"pending", "approved", "rejected"}


class ReturnRequest:
    """A return request for an order item."""

    def __init__(self, order_id: str, item_id: str, reason: str) -> None:
        if not order_id.strip():
            raise ValueError("RTR-0001: order_id cannot be empty")
        if not item_id.strip():
            raise ValueError("RTR-0002: item_id cannot be empty")
        if not reason.strip():
            raise ValueError("RTR-0003: reason cannot be empty")
        self.return_id = uuid.uuid4().hex
        self.order_id = order_id.strip()
        self.item_id = item_id.strip()
        self.reason = reason.strip()
        self.status = "pending"

    def approve(self) -> None:
        self.status = "approved"

    def reject(self) -> None:
        self.status = "rejected"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "return_id": self.return_id,
            "order_id": self.order_id,
            "item_id": self.item_id,
            "reason": self.reason,
            "status": self.status,
        }
