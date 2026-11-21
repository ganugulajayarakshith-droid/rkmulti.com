"""M23 Payroll — salary_calculator.

Purpose
-------
Computes net salary: gross - deductions + incentives.

Boundary
--------
* Payroll arithmetic. Money uses Decimal.

Code → tests/modules/m23_payroll/test_salary_calculator.py · 🔒 locked (M23).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import List, Optional

from modules.m23_payroll.deduction import Deduction
from modules.m23_payroll.incentive import Incentive
from modules.m23_payroll.salary_structure import SalaryStructure


@dataclass
class SalaryResult:
    gross: Decimal
    total_deductions: Decimal
    total_incentives: Decimal

    @property
    def net(self) -> Decimal:
        return self.gross - self.total_deductions + self.total_incentives


class SalaryCalculator:
    def calculate(
        self,
        structure: SalaryStructure,
        *,
        deductions: Optional[List[Deduction]] = None,
        incentives: Optional[List[Incentive]] = None,
    ) -> SalaryResult:
        total_deductions = sum((d.amount for d in (deductions or [])), Decimal("0"))
        total_incentives = sum((i.amount for i in (incentives or [])), Decimal("0"))
        return SalaryResult(structure.gross, total_deductions, total_incentives)
