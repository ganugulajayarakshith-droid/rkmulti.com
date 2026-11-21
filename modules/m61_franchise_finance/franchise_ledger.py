"""M61 Franchise Finance — franchise_ledger.

Purpose
-------
Per-franchisee income/expense ledger that computes revenue, expenses, and net
profit. Reuses M38 Income/Expense/FinancialReport for the accounting math.

Boundary
--------
* Aggregation + posting. Money uses Decimal.

Code → tests/modules/m61_franchise_finance/test_franchise_ledger.py · 🔒 locked (M61).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict

from modules.m38_accounting.expense import Expense
from modules.m38_accounting.financial_report import FinancialReport
from modules.m38_accounting.income import Income


class FranchiseLedger:
    def __init__(self, franchise_id: str) -> None:
        if not franchise_id.strip():
            raise ValueError("FLG-0001: franchise_id cannot be empty")
        self.franchise_id = franchise_id.strip()
        self._report = FinancialReport()

    def add_income(self, amount: object, *, business_line: str = "veg", reference: str = "") -> Income:
        income = Income(amount, business_line=business_line, reference=reference)
        self._report.add_income(income)
        return income

    def add_expense(self, amount: object, category: str = "other", *, business_line: str = "veg", reference: str = "") -> Expense:
        expense = Expense(amount, category=category, business_line=business_line, reference=reference)
        self._report.add_expense(expense)
        return expense

    @property
    def total_income(self) -> Decimal:
        return self._report.total_income

    @property
    def total_expense(self) -> Decimal:
        return self._report.total_expense

    @property
    def net_profit(self) -> Decimal:
        return self._report.net_profit

    def by_business_line(self) -> Dict[str, Dict[str, str]]:
        return self._report.by_business_line()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "franchise_id": self.franchise_id,
            "total_income": str(self.total_income),
            "total_expense": str(self.total_expense),
            "net_profit": str(self.net_profit),
            "by_business_line": self.by_business_line(),
        }
