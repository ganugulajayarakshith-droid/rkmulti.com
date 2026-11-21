"""M10 Weighing — quantity_adjustment.

Purpose
-------
Adjusts a quantity from ordered to actual and records the delta.

Boundary
--------
* Quantity adjustment. Quantity uses Decimal.

Code → tests/modules/m10_weighing/test_quantity_adjustment.py · 🔒 locked (M10).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import List


@dataclass
class QuantityAdjustmentRecord:
    item_ref: str
    ordered: Decimal
    actual: Decimal
    timestamp: float = field(default_factory=time.time)
    adjustment_id: str = field(default_factory=lambda: uuid.uuid4().hex)

    @property
    def delta(self) -> Decimal:
        return self.actual - self.ordered


class QuantityAdjustment:
    def __init__(self) -> None:
        self.records: List[QuantityAdjustmentRecord] = []

    def adjust(self, item_ref: str, ordered: object, actual: object) -> QuantityAdjustmentRecord:
        rec = QuantityAdjustmentRecord(item_ref, Decimal(str(ordered)), Decimal(str(actual)))
        self.records.append(rec)
        return rec

    def delta_for(self, item_ref: str) -> Decimal:
        return sum((r.delta for r in self.records if r.item_ref == item_ref), Decimal("0"))

    def __len__(self) -> int:
        return len(self.records)
