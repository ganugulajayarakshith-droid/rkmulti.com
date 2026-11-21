"""M43 Approval — approval_audit.

Purpose
-------
An audit trail of approval decisions for accountability.

Boundary
--------
* Audit record storage only.

Code → tests/modules/m43_rules_approval/test_approval_audit.py · 🔒 locked (M43).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, List, Optional


class ApprovalAudit:
    """Records approval decisions."""

    def __init__(self) -> None:
        self._entries: List[Dict[str, Any]] = []

    def record(
        self,
        request_id: str,
        action: str,
        *,
        approver_id: Optional[str] = None,
        note: str = "",
        on: Optional[dt.datetime] = None,
    ) -> None:
        if not request_id.strip():
            raise ValueError("APA-0001: request_id cannot be empty")
        if action not in {"approved", "rejected"}:
            raise ValueError(f"APA-0002: invalid action {action!r}")
        self._entries.append(
            {
                "audit_id": uuid.uuid4().hex,
                "request_id": request_id.strip(),
                "action": action,
                "approver_id": approver_id,
                "note": note,
                "on": (on or dt.datetime.now(dt.timezone.utc)).isoformat(),
            }
        )

    def entries(self, request_id: Optional[str] = None) -> List[Dict[str, Any]]:
        if request_id is None:
            return list(self._entries)
        return [e for e in self._entries if e["request_id"] == request_id]

    def to_dict(self) -> Dict[str, Any]:
        return {"entries": list(self._entries)}

    def __len__(self) -> int:
        return len(self._entries)
