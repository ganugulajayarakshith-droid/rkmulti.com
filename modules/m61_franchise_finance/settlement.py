"""M61 Franchise Finance — settlement.

Purpose
-------
A periodic settlement between Head Office and a franchisee: gross profit is
allocated by a ProfitShareRule and the franchisee's share is reduced by any
advance already paid, producing the net amount payable.

Boundary
--------
* Settlement data + allocation + status lifecycle. Money uses Decimal.

Code → tests/modules/m61_franchise_finance/test_settlement.py · 🔒 locked (M61).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

from modules.m61_franchise_finance.profit_share import ProfitShareRule

_STATUSES = {"draft", "computed", "approved", "paid"}


class Settlement:
    def __init__(
        self,
        settlement_id: str,
        franchise_id: str,
        *,
        period: str = "",
        revenue: object = "0",
        expenses: object = "0",
        franchisee_advance: object = "0",
        status: str = "draft",
    ) -> None:
        if not settlement_id.strip():
            raise ValueError("STL-0001: settlement_id cannot be empty")
        if not franchise_id.strip():
            raise ValueError("STL-0002: franchise_id cannot be empty")
        if status not in _STATUSES:
            raise ValueError(f"STL-0003: invalid status {status!r}")
        self.settlement_id = settlement_id.strip()
        self.franchise_id = franchise_id.strip()
        self.period = period
        self.revenue = Decimal(str(revenue))
        self.expenses = Decimal(str(expenses))
        self.franchisee_advance = Decimal(str(franchisee_advance))
        self.status = status
        self.franchisee_share: Optional[Decimal] = None
        self.head_office_share: Optional[Decimal] = None

    @property
    def gross_profit(self) -> Decimal:
        return self.revenue - self.expenses

    def compute(self, rule: ProfitShareRule) -> Dict[str, Decimal]:
        allocation = rule.allocate(self.gross_profit)
        self.franchisee_share = allocation["franchisee"]
        self.head_office_share = allocation["head_office"]
        self.status = "computed"
        return allocation

    @property
    def net_payable_to_franchisee(self) -> Decimal:
        if self.franchisee_share is None:
            raise ValueError("STL-0004: settlement not computed")
        return self.franchisee_share - self.franchisee_advance

    @property
    def net_payable_to_head_office(self) -> Decimal:
        if self.head_office_share is None:
            raise ValueError("STL-0004: settlement not computed")
        return self.head_office_share

    def approve(self) -> None:
        if self.status != "computed":
            raise ValueError(f"STL-0005: cannot approve from {self.status!r}")
        self.status = "approved"

    def mark_paid(self) -> None:
        if self.status != "approved":
            raise ValueError(f"STL-0006: cannot mark paid from {self.status!r}")
        self.status = "paid"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "settlement_id": self.settlement_id,
            "franchise_id": self.franchise_id,
            "period": self.period,
            "revenue": str(self.revenue),
            "expenses": str(self.expenses),
            "gross_profit": str(self.gross_profit),
            "franchisee_share": str(self.franchisee_share) if self.franchisee_share is not None else None,
            "head_office_share": str(self.head_office_share) if self.head_office_share is not None else None,
            "franchisee_advance": str(self.franchisee_advance),
            "net_payable_to_franchisee": str(self.net_payable_to_franchisee) if self.franchisee_share is not None else None,
            "status": self.status,
        }
