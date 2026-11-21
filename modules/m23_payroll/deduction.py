"""M23 Payroll — deduction.

Purpose
-------
A payroll deduction (PF, tax, advance recovery).

Boundary
--------
* Deduction data. Money uses Decimal.

Code → tests/modules/m23_payroll/test_deduction.py · 🔒 locked (M23).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional


class Deduction:
    def __init__(self, deduction_id: Optional[str], employee_id: str, amount: object, *, reason: str = "") -> None:
        if not employee_id.strip():
            raise ValueError("DED-0001: employee_id cannot be empty")
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("DED-0002: amount must be >= 0")
        self.deduction_id = deduction_id or uuid.uuid4().hex
        self.employee_id = employee_id.strip()
        self.amount = value
        self.reason = reason

    def to_dict(self) -> Dict[str, Any]:
        return {
            "deduction_id": self.deduction_id,
            "employee_id": self.employee_id,
            "amount": str(self.amount),
            "reason": self.reason,
        }
