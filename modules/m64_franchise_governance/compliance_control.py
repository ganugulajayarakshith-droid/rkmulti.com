"""M64 Franchise Governance — compliance_control.

Purpose
-------
A compliance control/checklist item tied to a policy, with severity and review
frequency.

Boundary
--------
* Reference data + validation.

Code → tests/modules/m64_franchise_governance/test_compliance_control.py · 🔒 locked (M64).
"""

from __future__ import annotations

from typing import Any, Dict

_VALID_SEVERITIES = {"critical", "high", "medium", "low"}
_VALID_FREQUENCIES = {"daily", "weekly", "monthly", "quarterly", "annual"}


class ComplianceControl:
    def __init__(
        self,
        control_id: str,
        policy_id: str,
        description: str,
        *,
        severity: str = "medium",
        frequency: str = "monthly",
    ) -> None:
        if not control_id.strip():
            raise ValueError("CCTL-0001: control_id cannot be empty")
        if not policy_id.strip():
            raise ValueError("CCTL-0002: policy_id cannot be empty")
        if not description.strip():
            raise ValueError("CCTL-0003: description cannot be empty")
        if severity not in _VALID_SEVERITIES:
            raise ValueError(f"CCTL-0004: invalid severity {severity!r}")
        if frequency not in _VALID_FREQUENCIES:
            raise ValueError(f"CCTL-0005: invalid frequency {frequency!r}")
        self.control_id = control_id.strip()
        self.policy_id = policy_id.strip()
        self.description = description.strip()
        self.severity = severity
        self.frequency = frequency

    def to_dict(self) -> Dict[str, Any]:
        return {
            "control_id": self.control_id,
            "policy_id": self.policy_id,
            "description": self.description,
            "severity": self.severity,
            "frequency": self.frequency,
        }
