"""M60 Inter-Branch Inventory — stock_requisition_service.

Purpose
-------
Orchestrates the inter-branch requisition lifecycle: submission, approval
(reusing M43 ApprovalWorkflow/ApprovalRequest), execution (reusing M60
InterBranchTransfer), and audit (reusing M52 AuditLog).

Boundary
--------
* Orchestration only. Data/calculation lives in sibling files.

Code → tests/modules/m60_inter_branch/test_stock_requisition_service.py · 🔒 locked (M60).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict, List, Optional

from modules.m09_inventory.stock_tracker import StockTracker
from modules.m43_rules_approval.approval_request import ApprovalRequest
from modules.m43_rules_approval.approval_workflow import ApprovalWorkflow
from modules.m52_support.audit_log import AuditLog
from modules.m60_inter_branch.inter_branch_transfer import InterBranchTransfer, TransferLine
from modules.m60_inter_branch.stock_visibility import StockVisibility
from modules.m60_inter_branch.transfer_requisition import RequisitionLine, TransferRequisition


class StockRequisitionService:
    def __init__(self, *, approval_workflow: Optional[ApprovalWorkflow] = None, audit: Optional[AuditLog] = None) -> None:
        self._workflow = approval_workflow if approval_workflow is not None else ApprovalWorkflow()
        self._audit = audit if audit is not None else AuditLog()
        self._requisitions: Dict[str, TransferRequisition] = {}
        self._approvals: Dict[str, ApprovalRequest] = {}
        self._visibility = StockVisibility()
        self._transfers: List[InterBranchTransfer] = []

    def create_requisition(
        self,
        requisition_id: str,
        from_branch: str,
        to_branch: str,
        *,
        lines: Optional[List[RequisitionLine]] = None,
    ) -> TransferRequisition:
        requisition = TransferRequisition(requisition_id, from_branch, to_branch, lines=lines)
        self._requisitions[requisition_id] = requisition
        return requisition

    def get(self, requisition_id: str) -> Optional[TransferRequisition]:
        return self._requisitions.get(requisition_id)

    def register_stock(self, branch_code: str, tracker: Optional[StockTracker] = None) -> None:
        self._visibility.register(branch_code, tracker)

    def submit(self, requisition_id: str, requester_id: str) -> TransferRequisition:
        requisition = self._require(requisition_id)
        requisition.submit()
        approval = ApprovalRequest(
            subject=f"Stock requisition {requisition_id}",
            amount=requisition.total_quantity(),
            requester_id=requester_id,
        )
        self._approvals[requisition_id] = approval
        if not self._workflow.requires_approval(approval.amount):
            approval.approve(requester_id, "auto-approved below threshold")
            requisition.approve()
        self._audit.record(requester_id, "submit", requisition_id, details={"total_quantity": str(requisition.total_quantity())})
        return requisition

    def needs_approval(self, requisition_id: str) -> bool:
        approval = self._approvals.get(requisition_id)
        if approval is None:
            raise ValueError(f"SRS-0003: requisition not submitted {requisition_id!r}")
        return self._workflow.requires_approval(approval.amount)

    def approvers_for(self, requisition_id: str) -> List[str]:
        approval = self._approvals.get(requisition_id)
        if approval is None:
            raise ValueError(f"SRS-0003: requisition not submitted {requisition_id!r}")
        return self._workflow.approvers_for(approval.amount)

    def approve(self, requisition_id: str, approver_id: str, note: str = "") -> TransferRequisition:
        requisition = self._require(requisition_id)
        approval = self._approvals.get(requisition_id)
        if approval is None:
            raise ValueError(f"SRS-0003: requisition not submitted {requisition_id!r}")
        if requisition.status != "submitted":
            raise ValueError(f"SRS-0004: requisition not pending approval {requisition_id!r}")
        approval.approve(approver_id, note)
        requisition.approve()
        self._audit.record(approver_id, "approve", requisition_id, details={"note": note})
        return requisition

    def reject(self, requisition_id: str, approver_id: str, note: str = "") -> TransferRequisition:
        requisition = self._require(requisition_id)
        approval = self._approvals.get(requisition_id)
        if approval is None:
            raise ValueError(f"SRS-0003: requisition not submitted {requisition_id!r}")
        if requisition.status != "submitted":
            raise ValueError(f"SRS-0004: requisition not pending approval {requisition_id!r}")
        approval.reject(approver_id, note)
        requisition.reject()
        self._audit.record(approver_id, "reject", requisition_id, details={"note": note})
        return requisition

    def execute(self, requisition_id: str, *, transfer_id: Optional[str] = None) -> InterBranchTransfer:
        requisition = self._require(requisition_id)
        if requisition.status != "approved":
            raise ValueError(f"SRS-0005: requisition must be approved {requisition_id!r}")
        lines = [TransferLine(line.product_id, line.quantity) for line in requisition.lines()]
        transfer = InterBranchTransfer(
            transfer_id or f"TR-{requisition_id}",
            requisition.from_branch,
            requisition.to_branch,
            lines=lines,
        )
        for line in requisition.lines():
            self._visibility.record_out(requisition.from_branch, line.product_id, line.quantity, reference=requisition_id)
            self._visibility.record_in(requisition.to_branch, line.product_id, line.quantity, reference=requisition_id)
        requisition.fulfil()
        self._transfers.append(transfer)
        self._audit.record("system", "execute", requisition_id, details={"transfer_id": transfer.transfer_id})
        return transfer

    def transfers(self) -> List[InterBranchTransfer]:
        return list(self._transfers)

    def stock(self, branch_code: str, product_id: str) -> Decimal:
        return self._visibility.branch_stock(branch_code, product_id)

    def _require(self, requisition_id: str) -> TransferRequisition:
        requisition = self._requisitions.get(requisition_id)
        if requisition is None:
            raise ValueError(f"SRS-0002: unknown requisition {requisition_id!r}")
        return requisition

    def __len__(self) -> int:
        return len(self._requisitions)
