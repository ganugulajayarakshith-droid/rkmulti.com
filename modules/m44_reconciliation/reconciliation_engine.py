"""M44 Reconciliation — reconciliation_engine.

Purpose
-------
Generic key→amount reconciler with a tolerance, producing matches, mismatches,
and mismatch alerts.

Boundary
--------
* Orchestration of key/amount reconciliation only.

Code → tests/modules/m44_reconciliation/test_reconciliation_engine.py · 🔒 locked (M44).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m44_reconciliation.mismatch_alert import MismatchAlert

_ZERO = Decimal("0")


class ReconciliationEngine:
    """Reconciles expected vs actual amounts by key."""

    def __init__(self, tolerance: object = "0") -> None:
        tolerance_dec = self._dec(tolerance)
        if tolerance_dec < 0:
            raise ValueError("RCE-0001: tolerance cannot be negative")
        self.tolerance = tolerance_dec
        self._alerts: List[MismatchAlert] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"RCE-0002: invalid decimal {value!r}") from exc

    def reconcile(self, expected: Dict[str, object], actual: Dict[str, object]) -> Dict[str, Any]:
        matched: Dict[str, Dict[str, str]] = {}
        mismatches: Dict[str, Dict[str, str]] = {}
        for key in sorted(set(expected) | set(actual)):
            exp = self._dec(expected.get(key, 0))
            act = self._dec(actual.get(key, 0))
            if abs(act - exp) <= self.tolerance:
                matched[key] = {"expected": str(exp), "actual": str(act)}
            else:
                variance = act - exp
                mismatches[key] = {"expected": str(exp), "actual": str(act), "variance": str(variance)}
                severity = "critical" if abs(variance) > self.tolerance + Decimal("100") else "warning"
                self._alerts.append(
                    MismatchAlert("reconciliation", f"{key} mismatch", severity=severity, reference=key)
                )
        return {"matched": matched, "mismatches": mismatches, "is_reconciled": not mismatches}

    def alerts(self) -> List[MismatchAlert]:
        return list(self._alerts)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "tolerance": str(self.tolerance),
            "alerts": [a.to_dict() for a in self._alerts],
        }

    def __len__(self) -> int:
        return len(self._alerts)
