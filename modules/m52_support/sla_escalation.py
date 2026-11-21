"""M52 Support — sla_escalation.

Purpose
-------
SLA response targets per severity and breach/escalation logic.

Boundary
--------
* SLA policy math only. No dispatch (see M48).

Code → tests/modules/m52_support/test_sla_escalation.py · 🔒 locked (M52).
"""

from __future__ import annotations

from typing import Any, Dict

_RESPONSE_HOURS = {"low": 48, "medium": 24, "high": 8, "critical": 2}
_NEXT_LEVEL = {"low": "medium", "medium": "high", "high": "critical"}


class SlaEscalation:
    """SLA response target for a severity level."""

    def __init__(self, severity: str) -> None:
        if severity not in _RESPONSE_HOURS:
            raise ValueError(f"SLA-0001: invalid severity {severity!r}")
        self.severity = severity

    @property
    def response_hours(self) -> int:
        return _RESPONSE_HOURS[self.severity]

    def is_breached(self, elapsed_hours: float) -> bool:
        if elapsed_hours < 0:
            raise ValueError("SLA-0002: elapsed_hours cannot be negative")
        return elapsed_hours > self.response_hours

    def escalate(self) -> "SlaEscalation":
        next_level = _NEXT_LEVEL.get(self.severity)
        if next_level is None:
            return self
        return SlaEscalation(next_level)

    def to_dict(self) -> Dict[str, Any]:
        return {"severity": self.severity, "response_hours": self.response_hours}
