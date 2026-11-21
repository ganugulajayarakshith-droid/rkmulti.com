"""M38 Accounting — financial_report.

Purpose
-------
Aggregates income and expense records into totals and business-line-wise
profit/loss.

Boundary
--------
* Aggregation only. Income/expense data lives in their own files.

Code → tests/modules/m38_accounting/test_financial_report.py · 🔒 locked (M38).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List, Optional

from modules.m38_accounting.expense import Expense
from modules.m38_accounting.income import Income

_ZERO = Decimal("0")


class FinancialReport:
    """Income vs expense aggregation."""

    def __init__(
        self,
        incomes: Optional[List[Income]] = None,
        expenses: Optional[List[Expense]] = None,
    ) -> None:
        self.incomes = list(incomes or [])
        self.expenses = list(expenses or [])

    def add_income(self, income: Income) -> None:
        self.incomes.append(income)

    def add_expense(self, expense: Expense) -> None:
        self.expenses.append(expense)

    @property
    def total_income(self) -> Decimal:
        return sum((income.amount for income in self.incomes), _ZERO)

    @property
    def total_expense(self) -> Decimal:
        return sum((expense.amount for expense in self.expenses), _ZERO)

    @property
    def net_profit(self) -> Decimal:
        return self.total_income - self.total_expense

    def by_business_line(self) -> Dict[str, Dict[str, str]]:
        lines: Dict[str, Dict[str, Decimal]] = {}
        for income in self.incomes:
            bucket = lines.setdefault(income.business_line, {"income": _ZERO, "expense": _ZERO})
            bucket["income"] += income.amount
        for expense in self.expenses:
            bucket = lines.setdefault(expense.business_line, {"income": _ZERO, "expense": _ZERO})
            bucket["expense"] += expense.amount
        return {
            line: {
                "income": str(v["income"]),
                "expense": str(v["expense"]),
                "profit": str(v["income"] - v["expense"]),
            }
            for line, v in lines.items()
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_income": str(self.total_income),
            "total_expense": str(self.total_expense),
            "net_profit": str(self.net_profit),
            "by_business_line": self.by_business_line(),
        }
