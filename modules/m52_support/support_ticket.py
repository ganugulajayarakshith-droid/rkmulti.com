"""M52 Support — support_ticket.

Purpose
-------
Customer support ticket with priority and lifecycle status.

Boundary
--------
* Ticket record + status only. Escalation policy lives in sla_escalation.

Code → tests/modules/m52_support/test_support_ticket.py · 🔒 locked (M52).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional

_STATUSES = {"open", "in_progress", "resolved", "closed"}
_PRIORITIES = {"low", "medium", "high", "critical"}


class SupportTicket:
    """A customer support ticket."""

    def __init__(self, customer_id: str, subject: str, *, priority: str = "medium") -> None:
        if not customer_id.strip():
            raise ValueError("TKT-0001: customer_id cannot be empty")
        if not subject.strip():
            raise ValueError("TKT-0002: subject cannot be empty")
        if priority not in _PRIORITIES:
            raise ValueError(f"TKT-0003: invalid priority {priority!r}")
        self.ticket_id = uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.subject = subject.strip()
        self.priority = priority
        self.status = "open"
        self.assigned_agent: Optional[str] = None

    def assign(self, agent_id: str) -> None:
        self.assigned_agent = agent_id.strip() or None

    def start(self) -> None:
        self.status = "in_progress"

    def resolve(self) -> None:
        self.status = "resolved"

    def close(self) -> None:
        self.status = "closed"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "ticket_id": self.ticket_id,
            "customer_id": self.customer_id,
            "subject": self.subject,
            "priority": self.priority,
            "status": self.status,
            "assigned_agent": self.assigned_agent,
        }
