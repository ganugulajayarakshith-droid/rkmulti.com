"""M43 Approval — approval_workflow.

Purpose
-------
Threshold-based approval workflow: each step maps an amount threshold to an
approver role.

Boundary
--------
* Workflow thresholds only.

Code → tests/modules/m43_rules_approval/test_approval_workflow.py · 🔒 locked (M43).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional, Tuple


class ApprovalWorkflow:
    """Amount-threshold approval steps."""

    def __init__(self, steps: Optional[List[Tuple[object, str]]] = None) -> None:
        self._steps: List[Tuple[Decimal, str]] = []
        for threshold, role in steps or []:
            self.add_step(threshold, role)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"APW-0001: invalid decimal {value!r}") from exc

    def add_step(self, threshold: object, approver_role: str) -> None:
        threshold_dec = self._dec(threshold)
        if threshold_dec < 0:
            raise ValueError("APW-0002: threshold cannot be negative")
        if not approver_role.strip():
            raise ValueError("APW-0003: approver_role cannot be empty")
        self._steps.append((threshold_dec, approver_role.strip()))
        self._steps.sort(key=lambda step: step[0])

    def requires_approval(self, amount: object) -> bool:
        amount_dec = self._dec(amount)
        return any(amount_dec >= threshold for threshold, _ in self._steps)

    def approvers_for(self, amount: object) -> List[str]:
        amount_dec = self._dec(amount)
        return [role for threshold, role in self._steps if amount_dec >= threshold]

    def steps(self) -> List[Dict[str, Any]]:
        return [{"threshold": str(t), "approver_role": r} for t, r in self._steps]

    def to_dict(self) -> Dict[str, Any]:
        return {"steps": self.steps()}

    def __len__(self) -> int:
        return len(self._steps)
