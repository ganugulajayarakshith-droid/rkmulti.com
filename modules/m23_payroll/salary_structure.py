"""M23 Payroll — salary_structure.

Purpose
-------
Salary structure: basic + HRA + allowances -> gross.

Boundary
--------
* Salary data. Money uses Decimal.

Code → tests/modules/m23_payroll/test_salary_structure.py · 🔒 locked (M23).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict


class SalaryStructure:
    def __init__(self, employee_id: str, *, basic: object = Decimal("0"), hra: object = Decimal("0"), allowances: object = Decimal("0")) -> None:
        if not employee_id.strip():
            raise ValueError("SS-0001: employee_id cannot be empty")
        self.employee_id = employee_id.strip()
        self.basic = self._validate(basic)
        self.hra = self._validate(hra)
        self.allowances = self._validate(allowances)

    @staticmethod
    def _validate(value: object) -> Decimal:
        amount = Decimal(str(value))
        if amount < 0:
            raise ValueError("SS-0002: amount must be >= 0")
        return amount

    @property
    def gross(self) -> Decimal:
        return self.basic + self.hra + self.allowances

    def to_dict(self) -> Dict[str, Any]:
        return {
            "employee_id": self.employee_id,
            "basic": str(self.basic),
            "hra": str(self.hra),
            "allowances": str(self.allowances),
            "gross": str(self.gross),
        }
