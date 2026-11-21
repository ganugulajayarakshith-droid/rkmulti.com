"""M60 Inter-Branch Inventory — transfer_reconciliation.

Purpose
-------
Reconciles dispatched vs received inter-branch quantities, reusing M44
ReconciliationEngine.

Boundary
--------
* Reconciliation orchestration. Quantity uses Decimal.

Code → tests/modules/m60_inter_branch/test_transfer_reconciliation.py · 🔒 locked (M60).
"""

from __future__ import annotations

from typing import Any, Dict, List

from modules.m44_reconciliation.mismatch_alert import MismatchAlert
from modules.m44_reconciliation.reconciliation_engine import ReconciliationEngine


class TransferReconciliation:
    def __init__(self, tolerance: object = "0") -> None:
        self._engine = ReconciliationEngine(tolerance)

    def reconcile(self, dispatched: Dict[str, object], received: Dict[str, object]) -> Dict[str, Any]:
        return self._engine.reconcile(dispatched, received)

    def alerts(self) -> List[MismatchAlert]:
        return self._engine.alerts()

    def is_reconciled(self, dispatched: Dict[str, object], received: Dict[str, object]) -> bool:
        result = self._engine.reconcile(dispatched, received)
        return bool(result["is_reconciled"])

    def __len__(self) -> int:
        return len(self._engine)
