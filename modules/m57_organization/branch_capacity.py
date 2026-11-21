"""M57 Organization & Branch Engine — branch_capacity.

Purpose
-------
Per-branch operational capacity: storage, order throughput, delivery radius,
and workforce. Registry answers whether a branch can accept more load.

Boundary
--------
* Capacity data + availability checks. Weights/distances use Decimal.

Code → tests/modules/m57_organization/test_branch_capacity.py · 🔒 locked (M57).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Dict, Optional


@dataclass
class BranchCapacity:
    branch_code: str
    max_storage_kg: Decimal
    max_orders_per_day: int
    delivery_radius_km: Decimal
    workforce: int


def _dec(value: object) -> Decimal:
    return Decimal(str(value))


class CapacityRegistry:
    def __init__(self) -> None:
        self._capacities: Dict[str, BranchCapacity] = {}

    def set_capacity(
        self,
        branch_code: str,
        *,
        max_storage_kg: object,
        max_orders_per_day: int,
        delivery_radius_km: object,
        workforce: int,
    ) -> BranchCapacity:
        if not branch_code.strip():
            raise ValueError("BC-0003: branch_code cannot be empty")
        storage = _dec(max_storage_kg)
        radius = _dec(delivery_radius_km)
        if storage < 0 or radius < 0:
            raise ValueError("BC-0001: capacity values cannot be negative")
        if max_orders_per_day < 0 or workforce < 0:
            raise ValueError("BC-0002: orders and workforce cannot be negative")
        capacity = BranchCapacity(
            branch_code=branch_code.strip(),
            max_storage_kg=storage,
            max_orders_per_day=max_orders_per_day,
            delivery_radius_km=radius,
            workforce=workforce,
        )
        self._capacities[branch_code.strip()] = capacity
        return capacity

    def get(self, branch_code: str) -> Optional[BranchCapacity]:
        return self._capacities.get(branch_code)

    def remove(self, branch_code: str) -> bool:
        return self._capacities.pop(branch_code, None) is not None

    def can_accept(self, branch_code: str, *, incoming_kg: object, current_kg: object) -> bool:
        capacity = self._capacities.get(branch_code)
        if capacity is None:
            return False
        return _dec(current_kg) + _dec(incoming_kg) <= capacity.max_storage_kg

    def total_storage_kg(self) -> Decimal:
        return sum((capacity.max_storage_kg for capacity in self._capacities.values()), Decimal("0"))

    def __len__(self) -> int:
        return len(self._capacities)
