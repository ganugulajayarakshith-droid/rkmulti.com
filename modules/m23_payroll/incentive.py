"""M23 Payroll — incentive.

Purpose
-------
An incentive/bonus record.

Boundary
--------
* Incentive data. Money uses Decimal.

Code → tests/modules/m23_payroll/test_incentive.py · 🔒 locked (M23).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional


class Incentive:
    def __init__(self, incentive_id: Optional[str], employee_id: str, amount: object, *, reason: str = "") -> None:
        if not employee_id.strip():
            raise ValueError("INC-0001: employee_id cannot be empty")
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("INC-0002: amount must be >= 0")
        self.incentive_id = incentive_id or uuid.uuid4().hex
        self.employee_id = employee_id.strip()
        self.amount = value
        self.reason = reason

    def to_dict(self) -> Dict[str, Any]:
        return {
            "incentive_id": self.incentive_id,
            "employee_id": self.employee_id,
            "amount": str(self.amount),
            "reason": self.reason,
        }
