"""M54 Copilot — insight_generator.

Purpose
-------
Summarizes a set of numeric metrics into total, average, best and worst.

Boundary
--------
* Aggregation only. No external data access.

Code → tests/modules/m54_copilot/test_insight_generator.py · 🔒 locked (M54).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict


class InsightGenerator:
    """Summarizes metrics into actionable numbers."""

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"IGE-0001: invalid decimal {value!r}") from exc

    def generate(self, metrics: Dict[str, object]) -> Dict[str, Any]:
        if not metrics:
            raise ValueError("IGE-0002: metrics cannot be empty")
        values = {name: self._dec(value) for name, value in metrics.items()}
        total = sum(values.values(), Decimal("0"))
        best = max(values, key=values.get)
        worst = min(values, key=values.get)
        return {
            "count": len(values),
            "total": str(total),
            "average": str(total / len(values)),
            "best": best,
            "worst": worst,
        }
