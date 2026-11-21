"""M39 Customer Credit — collection_reminder.

Purpose
-------
Reminders for overdue customer credit, with channel and lifecycle status.

Boundary
--------
* Reminder data only.

Code → tests/modules/m39_customer_credit/test_collection_reminder.py · 🔒 locked (M39).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_STATUSES = {"pending", "sent", "dismissed", "paid"}


class CollectionReminder:
    """A credit collection reminder."""

    def __init__(
        self,
        customer_id: str,
        amount_due: object,
        due_on: dt.date,
        *,
        channel: str = "whatsapp",
        status: str = "pending",
        reminder_id: Optional[str] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("CRM-0001: customer_id cannot be empty")
        amount = self._dec(amount_due)
        if amount <= 0:
            raise ValueError("CRM-0002: amount_due must be positive")
        if status not in _STATUSES:
            raise ValueError(f"CRM-0003: invalid status {status!r}")
        self.reminder_id = reminder_id or uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.amount_due = amount
        self.due_on = due_on
        self.channel = channel
        self.status = status
        self.sent_on: Optional[dt.date] = None

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CRM-0004: invalid decimal {value!r}") from exc

    def mark_sent(self, on: Optional[dt.date] = None) -> None:
        self.status = "sent"
        self.sent_on = on or dt.date.today()

    def mark_dismissed(self) -> None:
        self.status = "dismissed"

    def mark_paid(self) -> None:
        self.status = "paid"

    def is_overdue(self, on: Optional[dt.date] = None) -> bool:
        return (on or dt.date.today()) > self.due_on and self.status not in {"paid", "dismissed"}

    def to_dict(self) -> Dict[str, Any]:
        return {
            "reminder_id": self.reminder_id,
            "customer_id": self.customer_id,
            "amount_due": str(self.amount_due),
            "due_on": self.due_on.isoformat(),
            "channel": self.channel,
            "status": self.status,
            "sent_on": self.sent_on.isoformat() if self.sent_on else None,
        }
