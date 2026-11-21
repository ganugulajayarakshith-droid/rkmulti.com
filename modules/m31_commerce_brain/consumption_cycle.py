"""M31 Personal Commerce Brain — consumption_cycle.

Purpose
-------
How long a typical quantity of a product lasts for a customer. Used to turn
a purchase pattern into a "when will they run out / need again" estimate
(rice 28 days, water 7 days, laundry 10 days, veg 4 days style cycles).

Boundary
--------
* Cycle reference data + run-out math only. Prediction/ordering = M32.

Code → tests/modules/m31_commerce_brain/test_consumption_cycle.py · 🔒 locked (M31).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine

_ZERO = Decimal("0")

DEFAULT_CYCLES: List[tuple] = [
    ("rice", "kirana", "kg", "5", 28),
    ("atta", "kirana", "kg", "5", 15),
    ("oil", "kirana", "litre", "1", 30),
    ("dal", "kirana", "kg", "2", 21),
    ("water", "ro_water", "can", "2", 7),
    ("alkaline_water", "alkaline_water", "can", "2", 7),
    ("laundry", "laundry", "kg", "4", 10),
    ("vegetables", "veg", "kg", "3", 4),
    ("fruits", "fruits", "kg", "2", 4),
]


class ConsumptionCycle:
    """How long a typical quantity of one product lasts."""

    def __init__(
        self,
        product: str,
        business_line: str,
        unit: str,
        typical_quantity: object,
        cycle_days: int,
    ) -> None:
        if not product.strip():
            raise ValueError("CC-0001: product cannot be empty")
        if cycle_days <= 0:
            raise ValueError("CC-0002: cycle_days must be positive")
        try:
            typical = Decimal(str(typical_quantity))
        except InvalidOperation as exc:
            raise ValueError(f"CC-0003: invalid typical_quantity {typical_quantity!r}") from exc
        if typical <= 0:
            raise ValueError("CC-0004: typical_quantity must be positive")
        self.product = product.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.unit = unit
        self.typical_quantity = typical
        self.cycle_days = cycle_days

    @property
    def daily_consumption(self) -> Decimal:
        return self.typical_quantity / Decimal(self.cycle_days)

    def days_to_consume(self, quantity: object) -> Decimal:
        try:
            qty = Decimal(str(quantity))
        except InvalidOperation as exc:
            raise ValueError(f"CC-0005: invalid quantity {quantity!r}") from exc
        if qty < 0:
            raise ValueError("CC-0006: quantity cannot be negative")
        if qty == 0:
            return _ZERO
        return qty / self.daily_consumption

    def next_due_date(self, last_purchase_on: dt.date, quantity_on_hand: object = 0) -> dt.date:
        days = self.cycle_days if quantity_on_hand is None else int(self.days_to_consume(quantity_on_hand))
        return last_purchase_on + dt.timedelta(days=days)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product": self.product,
            "business_line": self.business_line,
            "unit": self.unit,
            "typical_quantity": str(self.typical_quantity),
            "cycle_days": self.cycle_days,
        }


class ConsumptionCycleCatalog:
    """Lookup of consumption cycles by product name."""

    def __init__(self, cycles: Optional[list] = None) -> None:
        self._cycles: Dict[str, ConsumptionCycle] = {}
        for item in cycles if cycles is not None else DEFAULT_CYCLES:
            cycle = item if isinstance(item, ConsumptionCycle) else ConsumptionCycle(*item)
            self._cycles[cycle.product] = cycle

    def get(self, product: str) -> Optional[ConsumptionCycle]:
        return self._cycles.get(product)

    def set(self, cycle: ConsumptionCycle) -> ConsumptionCycle:
        self._cycles[cycle.product] = cycle
        return cycle

    def products(self) -> List[str]:
        return list(self._cycles.keys())

    def to_dict(self) -> Dict[str, Any]:
        return {p: c.to_dict() for p, c in self._cycles.items()}

    def __len__(self) -> int:
        return len(self._cycles)
