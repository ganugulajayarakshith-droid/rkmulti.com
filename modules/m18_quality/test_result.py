"""M18 Quality & Food Safety — test_result.

Purpose
-------
A test result (TDS/pH/produce grade) with pass/fail against limits.

Boundary
--------
* Test data. Values use Decimal.

Code → tests/modules/m18_quality/test_test_result.py · 🔒 locked (M18).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class TestResult:
    __test__ = False  # Domain value object, not a pytest test class.

    def __init__(self, test_id: str, batch_id: str, parameter: str, value: object, *, minimum: object = None, maximum: object = None) -> None:
        if not test_id.strip():
            raise ValueError("TR-0001: test_id cannot be empty")
        if not batch_id.strip():
            raise ValueError("TR-0002: batch_id cannot be empty")
        if not parameter.strip():
            raise ValueError("TR-0003: parameter cannot be empty")
        self.test_id = test_id.strip()
        self.batch_id = batch_id.strip()
        self.parameter = parameter.strip()
        self.value = Decimal(str(value))
        self.minimum = Decimal(str(minimum)) if minimum is not None else None
        self.maximum = Decimal(str(maximum)) if maximum is not None else None

    @property
    def passed(self) -> bool:
        if self.minimum is not None and self.value < self.minimum:
            return False
        if self.maximum is not None and self.value > self.maximum:
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "test_id": self.test_id,
            "batch_id": self.batch_id,
            "parameter": self.parameter,
            "value": str(self.value),
            "passed": self.passed,
        }
