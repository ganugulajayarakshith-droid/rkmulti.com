"""M55 AI Governance — ai_usage_cost.

Purpose
-------
Tracks AI usage (calls) and cost per model using a per-call rate.

Boundary
--------
* Usage + cost math only. No billing (see M38).

Code → tests/modules/m55_ai_governance/test_ai_usage_cost.py · 🔒 locked (M55).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict


class AiUsageCost:
    """Tracks AI usage calls and cost."""

    def __init__(self, cost_per_call: object = "0.01") -> None:
        cost = self._dec(cost_per_call)
        if cost < 0:
            raise ValueError("AUC-0001: cost_per_call cannot be negative")
        self.cost_per_call = cost
        self._usage: Dict[str, Dict[str, Decimal]] = {}

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"AUC-0002: invalid decimal {value!r}") from exc

    def record(self, model_id: str, calls: int) -> None:
        if not model_id.strip():
            raise ValueError("AUC-0003: model_id cannot be empty")
        if calls < 0:
            raise ValueError("AUC-0004: calls cannot be negative")
        entry = self._usage.setdefault(model_id.strip(), {"calls": Decimal("0"), "cost": Decimal("0")})
        entry["calls"] += Decimal(calls)
        entry["cost"] += Decimal(calls) * self.cost_per_call

    def total_calls(self) -> Decimal:
        return sum((entry["calls"] for entry in self._usage.values()), Decimal("0"))

    def total_cost(self) -> Decimal:
        return sum((entry["cost"] for entry in self._usage.values()), Decimal("0"))

    def by_model(self) -> Dict[str, Dict[str, str]]:
        return {model: {"calls": str(entry["calls"]), "cost": str(entry["cost"])} for model, entry in self._usage.items()}

    def to_dict(self) -> Dict[str, Any]:
        return {
            "cost_per_call": str(self.cost_per_call),
            "total_calls": str(self.total_calls()),
            "total_cost": str(self.total_cost()),
            "by_model": self.by_model(),
        }

    def __len__(self) -> int:
        return len(self._usage)
