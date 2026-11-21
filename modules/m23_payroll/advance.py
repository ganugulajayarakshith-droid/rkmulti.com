"""M23 Payroll — advance.

Purpose
-------
A salary advance to an employee, adjustable against salary.

Boundary
--------
* Advance data + balance. Money uses Decimal.

Code → tests/modules/m23_payroll/test_advance.py · 🔒 locked (M23).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_STATUS = {"open", "adjusted", "settled"}


class Advance:
    def __init__(self, advance_id: Optional[str], employee_id: str, amount: object, *, status: str = "open") -> None:
        if not employee_id.strip():
            raise ValueError("ADV-0001: employee_id cannot be empty")
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("ADV-0002: amount must be >= 0")
        if status not in _VALID_STATUS:
            raise ValueError(f"ADV-0003: invalid status {status!r}")
        self.advance_id = advance_id or uuid.uuid4().hex
        self.employee_id = employee_id.strip()
        self.amount = value
        self.status = status
        self.adjusted = Decimal("0")

    @property
    def outstanding(self) -> Decimal:
        return self.amount - self.adjusted

    def adjust(self, amount: object) -> Decimal:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("ADV-0004: adjust amount must be >= 0")
        if self.outstanding - value < 0:
            raise ValueError("ADV-0005: adjustment exceeds outstanding")
        self.adjusted += value
        if self.outstanding == 0:
            self.status = "settled"
        return self.outstanding

    def to_dict(self) -> Dict[str, Any]:
        return {
            "advance_id": self.advance_id,
            "employee_id": self.employee_id,
            "amount": str(self.amount),
            "adjusted": str(self.adjusted),
            "outstanding": str(self.outstanding),
            "status": self.status,
        }
