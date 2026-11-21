"""M23 Payroll — salary_payment.

Purpose
-------
A salary payment record.

Boundary
--------
* Payment data. Money uses Decimal.

Code → tests/modules/m23_payroll/test_salary_payment.py · 🔒 locked (M23).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class SalaryPayment:
    def __init__(self, payment_id: Optional[str], employee_id: str, amount: object, *, period_id: Optional[str] = None, date: Optional[DateLike] = None, method: str = "bank") -> None:
        if not employee_id.strip():
            raise ValueError("SP-0001: employee_id cannot be empty")
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("SP-0002: amount must be >= 0")
        self.payment_id = payment_id or uuid.uuid4().hex
        self.employee_id = employee_id.strip()
        self.amount = value
        self.period_id = period_id
        self.date = _coerce_date(date)
        self.method = method

    def to_dict(self) -> Dict[str, Any]:
        return {
            "payment_id": self.payment_id,
            "employee_id": self.employee_id,
            "amount": str(self.amount),
            "period_id": self.period_id,
            "method": self.method,
        }
