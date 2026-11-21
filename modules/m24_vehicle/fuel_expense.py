"""M24 Vehicle / Transport — fuel_expense.

Purpose
-------
A fuel expense with litres and cost per litre.

Boundary
--------
* Expense data. Money uses Decimal.

Code → tests/modules/m24_vehicle/test_fuel_expense.py · 🔒 locked (M24).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class FuelExpense:
    def __init__(self, expense_id: Optional[str], vehicle_id: str, amount: object, *, litres: object = None, date: Optional[DateLike] = None) -> None:
        if not vehicle_id.strip():
            raise ValueError("FE-0001: vehicle_id cannot be empty")
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("FE-0002: amount must be >= 0")
        self.expense_id = expense_id or uuid.uuid4().hex
        self.vehicle_id = vehicle_id.strip()
        self.amount = value
        self.litres = Decimal(str(litres)) if litres is not None else None
        self.date = _coerce_date(date)

    def cost_per_litre(self) -> Optional[Decimal]:
        if not self.litres:
            return None
        return (self.amount / self.litres).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "expense_id": self.expense_id,
            "vehicle_id": self.vehicle_id,
            "amount": str(self.amount),
            "litres": str(self.litres) if self.litres is not None else None,
        }
