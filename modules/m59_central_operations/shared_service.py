"""M59 Central Operations — shared_service.

Purpose
-------
A central shared service (marketing, finance, IT, HR) whose cost is allocated
back to branches, equally or by weight.

Boundary
--------
* Allocation math. Money uses Decimal.

Code → tests/modules/m59_central_operations/test_shared_service.py · 🔒 locked (M59).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, List, Optional

_PAISE = Decimal("0.01")
_VALID_BASIS = {"equal", "weighted"}


@dataclass
class SharedServiceAllocation:
    service_id: str
    branch_code: str
    amount: Decimal


class SharedService:
    def __init__(self, service_id: str, name: str, *, cost: object = "0", basis: str = "equal") -> None:
        if not service_id.strip():
            raise ValueError("SS-0004: service_id cannot be empty")
        if not name.strip():
            raise ValueError("SS-0005: name cannot be empty")
        value = Decimal(str(cost))
        if value < 0:
            raise ValueError("SS-0006: cost cannot be negative")
        if basis not in _VALID_BASIS:
            raise ValueError(f"SS-0007: invalid basis {basis!r}")
        self.service_id = service_id.strip()
        self.name = name.strip()
        self.cost = value
        self.basis = basis
        self._allocations: List[SharedServiceAllocation] = []

    def allocate(self, branch_codes: List[str], weights: Optional[Dict[str, object]] = None) -> List[SharedServiceAllocation]:
        if not branch_codes:
            raise ValueError("SS-0001: branch_codes cannot be empty")
        if self.basis == "weighted":
            amounts = self._weighted_amounts(branch_codes, weights)
        else:
            amounts = self._equal_amounts(branch_codes)
        self._allocations = [
            SharedServiceAllocation(self.service_id, branch, amount)
            for branch, amount in amounts.items()
        ]
        return list(self._allocations)

    def _equal_amounts(self, branch_codes: List[str]) -> Dict[str, Decimal]:
        share = (self.cost / Decimal(len(branch_codes))).quantize(_PAISE)
        amounts = {branch.strip(): share for branch in branch_codes}
        return self._fix_remainder(amounts, branch_codes)

    def _weighted_amounts(self, branch_codes: List[str], weights: Optional[Dict[str, object]]) -> Dict[str, Decimal]:
        if not weights:
            raise ValueError("SS-0002: weights required for weighted allocation")
        weight_map = {branch.strip(): Decimal(str(weights.get(branch, 0))) for branch in branch_codes}
        total_weight = sum(weight_map.values(), Decimal("0"))
        if total_weight <= 0:
            raise ValueError("SS-0003: total weight must be > 0")
        amounts = {
            branch: (self.cost * weight / total_weight).quantize(_PAISE)
            for branch, weight in weight_map.items()
        }
        return self._fix_remainder(amounts, branch_codes)

    def _fix_remainder(self, amounts: Dict[str, Decimal], branch_codes: List[str]) -> Dict[str, Decimal]:
        shortfall = self.cost - sum(amounts.values(), Decimal("0"))
        if shortfall != 0 and branch_codes:
            last = branch_codes[-1].strip()
            amounts[last] = amounts[last] + shortfall
        return amounts

    def total_allocated(self) -> Decimal:
        return sum((allocation.amount for allocation in self._allocations), Decimal("0"))

    def unallocated(self) -> Decimal:
        return self.cost - self.total_allocated()

    def allocation_for(self, branch_code: str) -> Decimal:
        for allocation in self._allocations:
            if allocation.branch_code == branch_code:
                return allocation.amount
        return Decimal("0")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "service_id": self.service_id,
            "name": self.name,
            "cost": str(self.cost),
            "basis": self.basis,
            "allocations": [
                {"branch_code": a.branch_code, "amount": str(a.amount)} for a in self._allocations
            ],
        }
