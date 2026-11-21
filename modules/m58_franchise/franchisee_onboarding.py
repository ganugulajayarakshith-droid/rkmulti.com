"""M58 Franchise Management — franchisee_onboarding.

Purpose
-------
Lifecycle of a new franchisee: application approval (reusing M43
ApprovalRequest) followed by linear onboarding stages up to go-live.

Boundary
--------
* Stage transitions + application approval only.

Code → tests/modules/m58_franchise/test_franchisee_onboarding.py · 🔒 locked (M58).
"""

from __future__ import annotations

from typing import Any, Dict

from modules.m43_rules_approval.approval_request import ApprovalRequest

_STAGES = ("applied", "due_diligence", "approved", "agreement_signed", "training", "live", "rejected", "on_hold")
_NEXT = {
    "applied": "due_diligence",
    "due_diligence": "approved",
    "approved": "agreement_signed",
    "agreement_signed": "training",
    "training": "live",
}


class FranchiseeOnboarding:
    def __init__(self, application_id: str, franchise_id: str, *, application_fee: object = "0", stage: str = "applied") -> None:
        if not application_id.strip():
            raise ValueError("FOB-0001: application_id cannot be empty")
        if not franchise_id.strip():
            raise ValueError("FOB-0002: franchise_id cannot be empty")
        if stage not in _STAGES:
            raise ValueError(f"FOB-0003: invalid stage {stage!r}")
        self.application_id = application_id.strip()
        self.franchise_id = franchise_id.strip()
        self.stage = stage
        self._approval = ApprovalRequest(
            subject=f"Franchise application {self.application_id}",
            amount=application_fee,
            requester_id=self.franchise_id,
        )

    def approve_application(self, approver_id: str, note: str = "") -> None:
        if self.stage not in ("applied", "due_diligence"):
            raise ValueError(f"FOB-0004: cannot approve from stage {self.stage!r}")
        self._approval.approve(approver_id, note)
        self.stage = "approved"

    def reject_application(self, approver_id: str, note: str = "") -> None:
        if self.stage not in ("applied", "due_diligence"):
            raise ValueError(f"FOB-0005: cannot reject from stage {self.stage!r}")
        self._approval.reject(approver_id, note)
        self.stage = "rejected"

    def advance(self) -> str:
        next_stage = _NEXT.get(self.stage)
        if next_stage is None:
            raise ValueError(f"FOB-0006: no next stage from {self.stage!r}")
        self.stage = next_stage
        return self.stage

    def set_stage(self, stage: str) -> None:
        if stage not in _STAGES:
            raise ValueError(f"FOB-0003: invalid stage {stage!r}")
        self.stage = stage

    @property
    def is_live(self) -> bool:
        return self.stage == "live"

    @property
    def approval_status(self) -> str:
        return self._approval.status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "application_id": self.application_id,
            "franchise_id": self.franchise_id,
            "stage": self.stage,
            "approval": self._approval.to_dict(),
        }
