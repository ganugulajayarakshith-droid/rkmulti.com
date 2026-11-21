"""M61 Franchise Finance — settlement_reconciliation.

Purpose
-------
Reconciles expected settlement payables against actual bank/payment records,
reusing M44 ReconciliationEngine.

Boundary
--------
* Reconciliation orchestration. Money uses Decimal.

Code → tests/modules/m61_franchise_finance/test_settlement_reconciliation.py · 🔒 locked (M61).
"""

from __future__ import annotations

from typing import Any, Dict, List

from modules.m44_reconciliation.mismatch_alert import MismatchAlert
from modules.m44_reconciliation.reconciliation_engine import ReconciliationEngine


class SettlementReconciliation:
    def __init__(self, tolerance: object = "0") -> None:
        self._engine = ReconciliationEngine(tolerance)

    def reconcile(self, expected: Dict[str, object], actual: Dict[str, object]) -> Dict[str, Any]:
        return self._engine.reconcile(expected, actual)

    def alerts(self) -> List[MismatchAlert]:
        return self._engine.alerts()

    def is_reconciled(self, expected: Dict[str, object], actual: Dict[str, object]) -> bool:
        result = self._engine.reconcile(expected, actual)
        return bool(result["is_reconciled"])

    def __len__(self) -> int:
        return len(self._engine)
