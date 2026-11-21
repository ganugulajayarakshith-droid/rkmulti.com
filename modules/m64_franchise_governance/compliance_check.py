"""M64 Franchise Governance — compliance_check.

Purpose
-------
Records pass/fail results of compliance controls and computes the pass rate
and overall compliance.

Boundary
--------
* Result recording + aggregation. Ratio uses Decimal.

Code → tests/modules/m64_franchise_governance/test_compliance_check.py · 🔒 locked (M64).
"""

from __future__ import annotations

import datetime as dt
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any, Dict, List


@dataclass
class CheckResult:
    control_id: str
    passed: bool
    notes: str = ""
    result_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    at: str = field(default_factory=lambda: dt.datetime.now(dt.timezone.utc).isoformat())


class ComplianceCheck:
    def __init__(self) -> None:
        self._results: List[CheckResult] = []

    def record(self, control_id: str, passed: bool, notes: str = "") -> CheckResult:
        if not control_id.strip():
            raise ValueError("CCHK-0001: control_id cannot be empty")
        result = CheckResult(control_id.strip(), bool(passed), notes)
        self._results.append(result)
        return result

    def results(self) -> List[CheckResult]:
        return list(self._results)

    def passed_count(self) -> int:
        return sum(1 for result in self._results if result.passed)

    def failed_count(self) -> int:
        return sum(1 for result in self._results if not result.passed)

    def total(self) -> int:
        return len(self._results)

    def pass_rate(self) -> Decimal:
        if not self._results:
            return Decimal("0")
        return (Decimal(self.passed_count()) / Decimal(self.total())).quantize(Decimal("0.01"))

    def is_compliant(self) -> bool:
        return self.total() > 0 and self.failed_count() == 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total": self.total(),
            "passed": self.passed_count(),
            "failed": self.failed_count(),
            "pass_rate": str(self.pass_rate()),
            "is_compliant": self.is_compliant(),
            "results": [
                {"control_id": r.control_id, "passed": r.passed, "notes": r.notes}
                for r in self._results
            ],
        }
