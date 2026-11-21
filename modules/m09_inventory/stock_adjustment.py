"""M09 Inventory — stock_adjustment.

Purpose
-------
Manual stock adjustments (shrinkage, damage, recount) with reason.

Boundary
--------
* Adjustment ledger. Quantity uses Decimal.

Code → tests/modules/m09_inventory/test_stock_adjustment.py · 🔒 locked (M09).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import List, Optional


@dataclass
class StockAdjustmentRecord:
    product_id: str
    delta: Decimal
    reason: str = ""
    timestamp: float = field(default_factory=time.time)
    adjustment_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class StockAdjustment:
    def __init__(self) -> None:
        self.adjustments: List[StockAdjustmentRecord] = []

    def record(self, product_id: str, delta: object, reason: str = "") -> StockAdjustmentRecord:
        if not product_id.strip():
            raise ValueError("ADJ-0001: product_id cannot be empty")
        record = StockAdjustmentRecord(product_id.strip(), Decimal(str(delta)), reason)
        self.adjustments.append(record)
        return record

    def adjustments_for(self, product_id: str) -> List[StockAdjustmentRecord]:
        return [a for a in self.adjustments if a.product_id == product_id]

    def net_adjustment(self, product_id: str) -> Decimal:
        return sum((a.delta for a in self.adjustments_for(product_id)), Decimal("0"))

    def __len__(self) -> int:
        return len(self.adjustments)
