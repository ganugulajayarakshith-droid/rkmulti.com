"""M15 Production & Processing — process_cost.

Purpose
-------
Cost of a production batch: material + labour + overhead, with per-unit
cost over output quantity.

Boundary
--------
* Cost data + arithmetic. Money uses Decimal.

Code → tests/modules/m15_production/test_process_cost.py · 🔒 locked (M15).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict


class ProcessCost:
    def __init__(self, batch_id: str) -> None:
        if not batch_id.strip():
            raise ValueError("PC-0001: batch_id cannot be empty")
        self.batch_id = batch_id.strip()
        self.material_cost = Decimal("0")
        self.labour_cost = Decimal("0")
        self.overhead_cost = Decimal("0")

    def set_material_cost(self, amount: object) -> None:
        self.material_cost = self._validate(amount)

    def set_labour_cost(self, amount: object) -> None:
        self.labour_cost = self._validate(amount)

    def set_overhead_cost(self, amount: object) -> None:
        self.overhead_cost = self._validate(amount)

    @staticmethod
    def _validate(amount: object) -> Decimal:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("PC-0002: cost must be >= 0")
        return value

    @property
    def total_cost(self) -> Decimal:
        return self.material_cost + self.labour_cost + self.overhead_cost

    def cost_per_unit(self, output_quantity: object) -> Decimal:
        qty = Decimal(str(output_quantity))
        if qty <= 0:
            raise ValueError("PC-0003: output_quantity must be > 0")
        return self.total_cost / qty

    def to_dict(self) -> Dict[str, Any]:
        return {
            "batch_id": self.batch_id,
            "material_cost": str(self.material_cost),
            "labour_cost": str(self.labour_cost),
            "overhead_cost": str(self.overhead_cost),
            "total_cost": str(self.total_cost),
        }
