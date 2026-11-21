"""M46 Premises — utility_bill.

Purpose
-------
A utility bill record (electricity / water / gas / internet) with amount,
period, due date and paid status.

Boundary
--------
* Bill record + status only. No payment gateway (see M14).

Code → tests/modules/m46_premises/test_utility_bill.py · 🔒 locked (M46).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_BILL_TYPES = {"electricity", "water", "gas", "internet"}
_STATUSES = {"due", "paid"}


class UtilityBill:
    """A single utility bill."""

    def __init__(
        self,
        premises_id: str,
        bill_type: str,
        amount: object,
        *,
        period: str = "",
        due_date: Optional[dt.date] = None,
        status: str = "due",
    ) -> None:
        if not premises_id.strip():
            raise ValueError("UTL-0001: premises_id cannot be empty")
        if bill_type not in _BILL_TYPES:
            raise ValueError(f"UTL-0002: invalid bill_type {bill_type!r}")
        if status not in _STATUSES:
            raise ValueError(f"UTL-0003: invalid status {status!r}")
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("UTL-0004: amount must be positive")
        self.bill_id = uuid.uuid4().hex
        self.premises_id = premises_id.strip()
        self.bill_type = bill_type
        self.amount = amount_dec
        self.period = period.strip()
        self.due_date = due_date
        self.status = status

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"UTL-0005: invalid decimal {value!r}") from exc

    def is_overdue(self, on: dt.date) -> bool:
        return self.status == "due" and self.due_date is not None and on > self.due_date

    def mark_paid(self) -> None:
        self.status = "paid"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "bill_id": self.bill_id,
            "premises_id": self.premises_id,
            "bill_type": self.bill_type,
            "amount": str(self.amount),
            "period": self.period,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "status": self.status,
        }
