"""M38 Accounting — cost_allocation.

Purpose
-------
Allocates a shared cost across the seven business lines using configurable
weights, so business-wise profit/loss stays accurate.

Boundary
--------
* Cost allocation math only.

Code → tests/modules/m38_accounting/test_cost_allocation.py · 🔒 locked (M38).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine

_ZERO = Decimal("0")


class CostAllocation:
    """Weighted cost allocation across business lines."""

    def __init__(self, weights: Optional[Dict[str, object]] = None) -> None:
        self._weights: Dict[str, Decimal] = {
            line: Decimal("1") for line in BusinessLine.all_values()
        }
        for line, weight in (weights or {}).items():
            self.set_weight(line, weight)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CAL-0001: invalid decimal {value!r}") from exc

    def set_weight(self, business_line: str, weight: object) -> None:
        line = BusinessLine.parse(business_line).value
        weight_dec = self._dec(weight)
        if weight_dec < 0:
            raise ValueError("CAL-0002: weight cannot be negative")
        self._weights[line] = weight_dec

    def weight_of(self, business_line: str) -> Decimal:
        return self._weights.get(BusinessLine.parse(business_line).value, _ZERO)

    def allocate(self, total_cost: object) -> Dict[str, Decimal]:
        cost = self._dec(total_cost)
        if cost < 0:
            raise ValueError("CAL-0003: total_cost cannot be negative")
        total_weight = sum(self._weights.values(), _ZERO)
        if total_weight == 0:
            return {line: _ZERO for line in self._weights}
        allocated: Dict[str, Decimal] = {}
        assigned = _ZERO
        lines = list(self._weights.keys())
        for line in lines[:-1]:
            share = (cost * self._weights[line] / total_weight).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            allocated[line] = share
            assigned += share
        allocated[lines[-1]] = (cost - assigned).quantize(Decimal("0.01"))
        return allocated

    def to_dict(self) -> Dict[str, Any]:
        return {line: str(weight) for line, weight in self._weights.items()}
