"""M21 Delivery Intelligence — capacity_planner.

Purpose
-------
Plans vehicle capacity for a delivery load.

Boundary
--------
* Capacity arithmetic. Weight uses Decimal.

Code → tests/modules/m21_delivery_intelligence/test_capacity_planner.py · 🔒 locked (M21).
"""

from __future__ import annotations

from decimal import Decimal


class CapacityPlanner:
    def __init__(self, capacity: object) -> None:
        value = Decimal(str(capacity))
        if value < 0:
            raise ValueError("CP-0001: capacity must be >= 0")
        self.capacity = value
        self.loaded = Decimal("0")

    def can_load(self, quantity: object) -> bool:
        return self.loaded + Decimal(str(quantity)) <= self.capacity

    def load(self, quantity: object) -> Decimal:
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("CP-0002: quantity must be >= 0")
        if self.loaded + value > self.capacity:
            raise ValueError("CP-0003: exceeds capacity")
        self.loaded += value
        return self.loaded

    def remaining(self) -> Decimal:
        return self.capacity - self.loaded

    def utilization_percent(self) -> Decimal:
        if self.capacity == 0:
            return Decimal("0")
        return (self.loaded / self.capacity) * Decimal("100")
