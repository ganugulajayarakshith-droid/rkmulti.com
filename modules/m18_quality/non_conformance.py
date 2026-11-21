"""M18 Quality & Food Safety — non_conformance.

Purpose
-------
A non-conformance record with severity and status.

Boundary
--------
* NC data.

Code → tests/modules/m18_quality/test_non_conformance.py · 🔒 locked (M18).
"""

from __future__ import annotations

from typing import Any, Dict

_VALID_SEVERITY = {"minor", "major", "critical"}
_VALID_STATUS = {"open", "resolved"}


class NonConformance:
    def __init__(self, nc_id: str, description: str, *, severity: str = "minor", status: str = "open") -> None:
        if not nc_id.strip():
            raise ValueError("NC-0001: nc_id cannot be empty")
        if severity not in _VALID_SEVERITY:
            raise ValueError(f"NC-0002: invalid severity {severity!r}")
        if status not in _VALID_STATUS:
            raise ValueError(f"NC-0003: invalid status {status!r}")
        self.nc_id = nc_id.strip()
        self.description = description
        self.severity = severity
        self.status = status

    def resolve(self) -> None:
        self.status = "resolved"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "nc_id": self.nc_id,
            "description": self.description,
            "severity": self.severity,
            "status": self.status,
        }
