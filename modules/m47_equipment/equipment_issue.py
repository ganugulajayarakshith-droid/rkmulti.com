"""M47 Equipment — equipment_issue.

Purpose
-------
Tracks an equipment issue (breakdown / fault) through open → resolved.

Boundary
--------
* Issue record + status only. No repair workflow (see M25).

Code → tests/modules/m47_equipment/test_equipment_issue.py · 🔒 locked (M47).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional

_SEVERITIES = {"low", "medium", "high", "critical"}
_STATUSES = {"open", "resolved"}


class EquipmentIssue:
    """An equipment issue record."""

    def __init__(self, equipment_id: str, description: str, *, severity: str = "medium") -> None:
        if not equipment_id.strip():
            raise ValueError("EQI-0001: equipment_id cannot be empty")
        if not description.strip():
            raise ValueError("EQI-0002: description cannot be empty")
        if severity not in _SEVERITIES:
            raise ValueError(f"EQI-0003: invalid severity {severity!r}")
        self.issue_id = uuid.uuid4().hex
        self.equipment_id = equipment_id.strip()
        self.description = description.strip()
        self.severity = severity
        self.status = "open"
        self.resolved_at: Optional[dt.date] = None

    def resolve(self, on: Optional[dt.date] = None) -> None:
        self.status = "resolved"
        self.resolved_at = on or dt.date.today()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "issue_id": self.issue_id,
            "equipment_id": self.equipment_id,
            "description": self.description,
            "severity": self.severity,
            "status": self.status,
            "resolved_at": self.resolved_at.isoformat() if self.resolved_at else None,
        }
