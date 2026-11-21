"""M52 Support — complaint.

Purpose
-------
Customer complaint record with severity and resolution status.

Boundary
--------
* Complaint record + status only. Refund/return live in their own files.

Code → tests/modules/m52_support/test_complaint.py · 🔒 locked (M52).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict

_SEVERITIES = {"low", "medium", "high"}
_STATUSES = {"open", "investigating", "resolved"}


class Complaint:
    """A customer complaint."""

    def __init__(self, customer_id: str, category: str, description: str, *, severity: str = "medium") -> None:
        if not customer_id.strip():
            raise ValueError("CMP-0001: customer_id cannot be empty")
        if not category.strip():
            raise ValueError("CMP-0002: category cannot be empty")
        if not description.strip():
            raise ValueError("CMP-0003: description cannot be empty")
        if severity not in _SEVERITIES:
            raise ValueError(f"CMP-0004: invalid severity {severity!r}")
        self.complaint_id = uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.category = category.strip()
        self.description = description.strip()
        self.severity = severity
        self.status = "open"

    def investigate(self) -> None:
        self.status = "investigating"

    def resolve(self) -> None:
        self.status = "resolved"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "complaint_id": self.complaint_id,
            "customer_id": self.customer_id,
            "category": self.category,
            "description": self.description,
            "severity": self.severity,
            "status": self.status,
        }
