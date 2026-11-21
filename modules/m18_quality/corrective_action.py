"""M18 Quality & Food Safety — corrective_action.

Purpose
-------
A corrective action linked to a non-conformance.

Boundary
--------
* CAPA data.

Code → tests/modules/m18_quality/test_corrective_action.py · 🔒 locked (M18).
"""

from __future__ import annotations

from typing import Any, Dict

_VALID_STATUS = {"open", "in_progress", "completed"}


class CorrectiveAction:
    def __init__(self, action_id: str, nc_id: str, description: str, *, status: str = "open") -> None:
        if not action_id.strip():
            raise ValueError("CA-0001: action_id cannot be empty")
        if not nc_id.strip():
            raise ValueError("CA-0002: nc_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"CA-0003: invalid status {status!r}")
        self.action_id = action_id.strip()
        self.nc_id = nc_id.strip()
        self.description = description
        self.status = status

    def set_status(self, status: str) -> None:
        if status not in _VALID_STATUS:
            raise ValueError(f"CA-0004: invalid status {status!r}")
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "action_id": self.action_id,
            "nc_id": self.nc_id,
            "description": self.description,
            "status": self.status,
        }
