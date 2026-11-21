"""M44 Reconciliation — mismatch_alert.

Purpose
-------
An alert raised for a reconciliation mismatch.

Boundary
--------
* Alert data only.

Code → tests/modules/m44_reconciliation/test_mismatch_alert.py · 🔒 locked (M44).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional

_SEVERITIES = {"info", "warning", "critical"}


class MismatchAlert:
    """A reconciliation mismatch alert."""

    def __init__(
        self,
        alert_type: str,
        message: str,
        *,
        severity: str = "warning",
        reference: str = "",
        alert_id: Optional[str] = None,
    ) -> None:
        if not alert_type.strip():
            raise ValueError("MMA-0001: alert_type cannot be empty")
        if not message.strip():
            raise ValueError("MMA-0002: message cannot be empty")
        if severity not in _SEVERITIES:
            raise ValueError(f"MMA-0003: invalid severity {severity!r}")
        self.alert_id = alert_id or uuid.uuid4().hex
        self.alert_type = alert_type.strip()
        self.message = message.strip()
        self.severity = severity
        self.reference = reference

    def to_dict(self) -> Dict[str, Any]:
        return {
            "alert_id": self.alert_id,
            "alert_type": self.alert_type,
            "message": self.message,
            "severity": self.severity,
            "reference": self.reference,
        }
