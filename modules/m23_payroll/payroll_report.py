"""M23 Payroll — payroll_report.

Purpose
-------
Aggregates salary payments for a period.

Boundary
--------
* Report aggregation. Money uses Decimal.

Code → tests/modules/m23_payroll/test_payroll_report.py · 🔒 locked (M23).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List

from modules.m23_payroll.salary_payment import SalaryPayment


class PayrollReport:
    def __init__(self, period_id: str) -> None:
        if not period_id.strip():
            raise ValueError("PRPT-0001: period_id cannot be empty")
        self.period_id = period_id.strip()
        self.payments: List[SalaryPayment] = []

    def add_payment(self, payment: SalaryPayment) -> None:
        self.payments.append(payment)

    def total_paid(self) -> Decimal:
        return sum((p.amount for p in self.payments), Decimal("0"))

    def employee_count(self) -> int:
        return len({p.employee_id for p in self.payments})

    def to_dict(self) -> Dict[str, Any]:
        return {
            "period_id": self.period_id,
            "total_paid": str(self.total_paid()),
            "employee_count": self.employee_count(),
            "payment_count": len(self.payments),
        }
