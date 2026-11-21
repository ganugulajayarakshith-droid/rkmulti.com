"""M59 Central Operations — central_report.

Purpose
-------
Consolidated cross-branch reporting: tabular reports via M45 ReportBuilder and
branch-total variance reconciliation via M44 ReconciliationEngine.

Boundary
--------
* Report assembly + reconciliation orchestration.

Code → tests/modules/m59_central_operations/test_central_report.py · 🔒 locked (M59).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m44_reconciliation.mismatch_alert import MismatchAlert
from modules.m44_reconciliation.reconciliation_engine import ReconciliationEngine
from modules.m45_document_report.report_builder import ReportBuilder


class CentralReport:
    def __init__(self, *, tolerance: object = "0") -> None:
        self._builder = ReportBuilder()
        self._reconciler = ReconciliationEngine(tolerance)

    def build(self, title: str, headers: List[str], rows: List[List[object]]) -> Dict[str, Any]:
        return self._builder.build(title, headers, rows)

    def reconcile(self, expected: Dict[str, object], actual: Dict[str, object]) -> Dict[str, Any]:
        return self._reconciler.reconcile(expected, actual)

    def alerts(self) -> List[MismatchAlert]:
        return self._reconciler.alerts()

    def is_reconciled(self, expected: Dict[str, object], actual: Dict[str, object]) -> bool:
        result = self._reconciler.reconcile(expected, actual)
        return bool(result["is_reconciled"])

    def __len__(self) -> int:
        return len(self._reconciler)
