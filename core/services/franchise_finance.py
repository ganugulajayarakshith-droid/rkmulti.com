"""M61 Franchise Finance & Settlement — persistence-aware service.

Orchestrates franchise registration, income/expense ledgers, settlement
generation/approval/payment, and settlement reconciliation. Business rules are
delegated to ``modules.m61_franchise_finance``; state is persisted through
``core.repositories.FranchiseFinanceRepository``.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session

from core import models as m
from core.repositories import FranchiseFinanceRepository
from core.services.exceptions import ConflictError, NotFoundError
from modules.m61_franchise_finance.franchise_ledger import FranchiseLedger
from modules.m61_franchise_finance.profit_share import ProfitShareRule
from modules.m61_franchise_finance.settlement import Settlement
from modules.m61_franchise_finance.settlement_reconciliation import SettlementReconciliation


def _clean(value: object) -> str:
    """Render a Decimal without trailing zeros (whole numbers become ints)."""
    number = Decimal(str(value))
    if number == number.to_integral_value():
        return str(int(number))
    return format(number, "f")


def _settlement_from_row(row: m.FranchiseSettlement) -> Settlement:
    settlement = Settlement(
        row.settlement_id,
        row.franchise_id,
        period=row.period,
        revenue=row.revenue,
        expenses=row.expenses,
        franchisee_advance=row.franchisee_advance,
        status=row.status,
    )
    if row.franchisee_share is not None:
        settlement.franchisee_share = Decimal(str(row.franchisee_share))
        settlement.head_office_share = Decimal(str(row.head_office_share))
    return settlement


class FranchiseFinanceService:
    def __init__(self, session: Session, *, profit_share: Optional[ProfitShareRule] = None) -> None:
        self.session = session
        self.repo = FranchiseFinanceRepository(session)
        self.profit_share = profit_share or ProfitShareRule()

    # -- registration -------------------------------------------------------
    def register_franchise(self, franchise_id: str, *, name: Optional[str] = None) -> Dict[str, Any]:
        if not franchise_id or not franchise_id.strip():
            raise ValueError("FFS-0004: franchise_id cannot be empty")
        if self.repo.get_franchise(franchise_id.strip()) is not None:
            raise ConflictError(f"FFS-0001: franchise already registered {franchise_id!r}")
        return self.repo.add_franchise(franchise_id.strip(), name=name).to_dict()

    def list_franchises(self) -> List[Dict[str, Any]]:
        return [row.to_dict() for row in self.repo.list_franchises()]

    def get_franchise(self, franchise_id: str) -> Optional[Dict[str, Any]]:
        row = self.repo.get_franchise(franchise_id)
        return row.to_dict() if row else None

    # -- ledger -------------------------------------------------------------
    def record_income(
        self,
        franchise_id: str,
        amount: object,
        *,
        business_line: str = "veg",
        reference: str = "",
    ) -> Dict[str, Any]:
        self._require_franchise(franchise_id)
        row = self.repo.add_ledger_entry(
            franchise_id, "income", amount, business_line=business_line, reference=reference
        )
        return row.to_dict()

    def record_expense(
        self,
        franchise_id: str,
        amount: object,
        category: str = "other",
        *,
        business_line: str = "veg",
        reference: str = "",
    ) -> Dict[str, Any]:
        self._require_franchise(franchise_id)
        row = self.repo.add_ledger_entry(
            franchise_id, "expense", amount, business_line=business_line, category=category, reference=reference
        )
        return row.to_dict()

    def ledger_summary(self, franchise_id: str) -> Dict[str, Any]:
        self._require_franchise(franchise_id)
        ledger = FranchiseLedger(franchise_id)
        for entry in self.repo.ledger_entries(franchise_id):
            if entry.entry_type == "income":
                ledger.add_income(_clean(entry.amount), business_line=entry.business_line, reference=entry.reference or "")
            else:
                ledger.add_expense(
                    _clean(entry.amount),
                    category=entry.category or "other",
                    business_line=entry.business_line,
                    reference=entry.reference or "",
                )
        return ledger.to_dict()

    # -- settlements --------------------------------------------------------
    def generate_settlement(self, franchise_id: str, settlement_id: str, *, period: str = "") -> Dict[str, Any]:
        self._require_franchise(franchise_id)
        income = self.repo.income_total(franchise_id)
        expense = self.repo.expense_total(franchise_id)
        settlement = Settlement(settlement_id, franchise_id, period=period, revenue=income, expenses=expense)
        settlement.compute(self.profit_share)
        self.repo.save_settlement(
            settlement_id,
            franchise_id,
            period=period,
            revenue=income,
            expenses=expense,
            franchisee_share=settlement.franchisee_share,
            head_office_share=settlement.head_office_share,
            status=settlement.status,
        )
        return self.repo.get_settlement(settlement_id).to_dict()

    def get_settlement(self, settlement_id: str) -> Optional[Dict[str, Any]]:
        row = self.repo.get_settlement(settlement_id)
        return row.to_dict() if row else None

    def list_settlements(self, franchise_id: Optional[str] = None) -> List[Dict[str, Any]]:
        return [row.to_dict() for row in self.repo.list_settlements(franchise_id)]

    def approve_settlement(self, settlement_id: str, approver_id: str) -> Dict[str, Any]:
        row = self.repo.get_settlement(settlement_id)
        if row is None:
            raise NotFoundError(f"FFS-0003: unknown settlement {settlement_id!r}")
        settlement = _settlement_from_row(row)
        settlement.approve()
        self.repo.update_settlement(settlement_id, status=settlement.status)
        return self.repo.get_settlement(settlement_id).to_dict()

    def mark_settlement_paid(self, settlement_id: str) -> Dict[str, Any]:
        row = self.repo.get_settlement(settlement_id)
        if row is None:
            raise NotFoundError(f"FFS-0003: unknown settlement {settlement_id!r}")
        settlement = _settlement_from_row(row)
        settlement.mark_paid()
        self.repo.update_settlement(settlement_id, status=settlement.status)
        return self.repo.get_settlement(settlement_id).to_dict()

    def reconcile(
        self,
        expected: Dict[str, object],
        actual: Dict[str, object],
        *,
        tolerance: object = "0",
    ) -> Dict[str, Any]:
        return SettlementReconciliation(tolerance).reconcile(expected, actual)

    # -- helpers ------------------------------------------------------------
    def _require_franchise(self, franchise_id: str) -> None:
        if self.repo.get_franchise(franchise_id) is None:
            raise NotFoundError(f"FFS-0002: unknown franchise {franchise_id!r}")
