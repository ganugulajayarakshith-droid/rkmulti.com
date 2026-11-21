"""M39 Customer Credit — credit_account.

Purpose
-------
A customer credit (udhaar) account with lifecycle status.

Boundary
--------
* Account status only. Limits/ledger live in their own files.

Code → tests/modules/m39_customer_credit/test_credit_account.py · 🔒 locked (M39).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional

_STATUSES = {"active", "suspended", "closed"}


class CreditAccount:
    """A customer's credit account."""

    def __init__(
        self,
        customer_id: str,
        *,
        status: str = "active",
        opened_on: Optional[dt.date] = None,
        account_id: Optional[str] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("CAC-0001: customer_id cannot be empty")
        if status not in _STATUSES:
            raise ValueError(f"CAC-0002: invalid status {status!r}")
        self.account_id = account_id or uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.status = status
        self.opened_on = opened_on or dt.date.today()

    def suspend(self) -> None:
        self.status = "suspended"

    def activate(self) -> None:
        self.status = "active"

    def close(self) -> None:
        self.status = "closed"

    def is_active(self) -> bool:
        return self.status == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "account_id": self.account_id,
            "customer_id": self.customer_id,
            "status": self.status,
            "opened_on": self.opened_on.isoformat(),
        }
