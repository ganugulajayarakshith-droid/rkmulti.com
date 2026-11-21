"""M44 Reconciliation — reconciliation_report.

Purpose
-------
Aggregates reconciliation results into a summary report with mismatch counts.

Boundary
--------
* Report aggregation only.

Code → tests/modules/m44_reconciliation/test_reconciliation_report.py · 🔒 locked (M44).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional


class ReconciliationReport:
    """A summary of reconciliation results."""

    def __init__(self, title: str = "") -> None:
        self.title = title
        self._results: List[Dict[str, Any]] = []

    def add(self, result: Dict[str, Any]) -> None:
        if not isinstance(result, dict) or "mismatches" not in result:
            raise ValueError("RCR-0001: result must be a dict with 'mismatches'")
        self._results.append(result)

    def results(self) -> List[Dict[str, Any]]:
        return list(self._results)

    def total_mismatches(self) -> int:
        return sum(len(r["mismatches"]) for r in self._results)

    def is_clean(self) -> bool:
        return self.total_mismatches() == 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "results": list(self._results),
            "total_mismatches": self.total_mismatches(),
            "is_clean": self.is_clean(),
        }

    def __len__(self) -> int:
        return len(self._results)
