"""M61 Franchise Finance — franchise_finance_service.

Purpose
-------
Orchestrates franchisee ledgers, credits, and settlements: generate settlements
using the profit-share rule, gate approval via M43 ApprovalWorkflow, and audit
every significant action via M52 AuditLog.

Boundary
--------
* Orchestration only. Data/calculation lives in sibling files.

Code → tests/modules/m61_franchise_finance/test_franchise_finance_service.py · 🔒 locked (M61).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict, List, Optional

from modules.m14_payment.payment import Payment
from modules.m43_rules_approval.approval_workflow import ApprovalWorkflow
from modules.m52_support.audit_log import AuditLog
from modules.m61_franchise_finance.franchise_credit import FranchiseCredit
from modules.m61_franchise_finance.franchise_ledger import FranchiseLedger
from modules.m61_franchise_finance.profit_share import ProfitShareRule
from modules.m61_franchise_finance.settlement import Settlement


class FranchiseFinanceService:
    def __init__(
        self,
        *,
        profit_share: Optional[ProfitShareRule] = None,
        approval_workflow: Optional[ApprovalWorkflow] = None,
        audit: Optional[AuditLog] = None,
    ) -> None:
        self._profit_share = profit_share if profit_share is not None else ProfitShareRule()
        self._workflow = approval_workflow if approval_workflow is not None else ApprovalWorkflow()
        self._audit = audit if audit is not None else AuditLog()
        self._ledgers: Dict[str, FranchiseLedger] = {}
        self._credits: Dict[str, FranchiseCredit] = {}
        self._settlements: Dict[str, Settlement] = {}
        self._payments: List[Payment] = []

    def register_franchise(self, franchise_id: str) -> FranchiseLedger:
        if franchise_id in self._ledgers:
            raise ValueError(f"FFS-0001: franchise already registered {franchise_id!r}")
        ledger = FranchiseLedger(franchise_id)
        self._ledgers[franchise_id] = ledger
        self._credits[franchise_id] = FranchiseCredit(franchise_id)
        self._audit.record("system", "register_franchise", franchise_id)
        return ledger

    def ledger(self, franchise_id: str) -> FranchiseLedger:
        return self._require_ledger(franchise_id)

    def credit(self, franchise_id: str) -> FranchiseCredit:
        if franchise_id not in self._credits:
            raise ValueError(f"FFS-0002: unknown franchise {franchise_id!r}")
        return self._credits[franchise_id]

    def record_income(self, franchise_id: str, amount: object, *, business_line: str = "veg", reference: str = "") -> None:
        self._require_ledger(franchise_id).add_income(amount, business_line=business_line, reference=reference)
        self._audit.record("system", "record_income", franchise_id, details={"amount": str(amount)})

    def record_expense(self, franchise_id: str, amount: object, category: str = "other", *, business_line: str = "veg", reference: str = "") -> None:
        self._require_ledger(franchise_id).add_expense(amount, category=category, business_line=business_line, reference=reference)
        self._audit.record("system", "record_expense", franchise_id, details={"amount": str(amount)})

    def generate_settlement(self, franchise_id: str, settlement_id: str, *, period: str = "") -> Settlement:
        ledger = self._require_ledger(franchise_id)
        settlement = Settlement(
            settlement_id,
            franchise_id,
            period=period,
            revenue=ledger.total_income,
            expenses=ledger.total_expense,
        )
        settlement.compute(self._profit_share)
        self._settlements[settlement_id] = settlement
        self._audit.record("system", "generate_settlement", franchise_id, details={"settlement_id": settlement_id})
        return settlement

    def settlement(self, settlement_id: str) -> Optional[Settlement]:
        return self._settlements.get(settlement_id)

    def settlement_requires_approval(self, settlement_id: str) -> bool:
        settlement = self._require_settlement(settlement_id)
        return self._workflow.requires_approval(settlement.gross_profit)

    def settlement_approvers(self, settlement_id: str) -> List[str]:
        settlement = self._require_settlement(settlement_id)
        return self._workflow.approvers_for(settlement.gross_profit)

    def approve_settlement(self, settlement_id: str, approver_id: str) -> Settlement:
        settlement = self._require_settlement(settlement_id)
        settlement.approve()
        self._audit.record(approver_id, "approve_settlement", settlement_id)
        return settlement

    def mark_settlement_paid(self, settlement_id: str) -> Settlement:
        settlement = self._require_settlement(settlement_id)
        settlement.mark_paid()
        payable = settlement.net_payable_to_franchisee
        if payable > 0:
            self._payments.append(
                Payment(None, payable, invoice_id=settlement_id, method="bank_transfer", status="success")
            )
        self._audit.record("system", "mark_settlement_paid", settlement_id)
        return settlement

    def payments(self) -> List[Payment]:
        return list(self._payments)

    def net_profit(self, franchise_id: str) -> Decimal:
        return self._require_ledger(franchise_id).net_profit

    def _require_ledger(self, franchise_id: str) -> FranchiseLedger:
        ledger = self._ledgers.get(franchise_id)
        if ledger is None:
            raise ValueError(f"FFS-0002: unknown franchise {franchise_id!r}")
        return ledger

    def _require_settlement(self, settlement_id: str) -> Settlement:
        settlement = self._settlements.get(settlement_id)
        if settlement is None:
            raise ValueError(f"FFS-0003: unknown settlement {settlement_id!r}")
        return settlement

    def __len__(self) -> int:
        return len(self._ledgers)
