"""M09 Inventory — wastage_tracker.

Purpose
-------
Tracks wastage/spoilage with reasons and totals (freshness loss, damage).

Boundary
--------
* Wastage ledger. Quantity uses Decimal.

Code → tests/modules/m09_inventory/test_wastage_tracker.py · 🔒 locked (M09).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import List, Optional


@dataclass
class WastageRecord:
    product_id: str
    quantity: Decimal
    reason: str = ""
    timestamp: float = field(default_factory=time.time)
    record_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class WastageTracker:
    def __init__(self) -> None:
        self.records: List[WastageRecord] = []

    def record_wastage(self, product_id: str, quantity: object, reason: str = "") -> WastageRecord:
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("WST-0001: quantity must be >= 0")
        record = WastageRecord(product_id, value, reason)
        self.records.append(record)
        return record

    def total_wastage(self, product_id: Optional[str] = None) -> Decimal:
        if product_id is None:
            return sum((r.quantity for r in self.records), Decimal("0"))
        return sum((r.quantity for r in self.records if r.product_id == product_id), Decimal("0"))

    def records_for(self, product_id: str) -> List[WastageRecord]:
        return [r for r in self.records if r.product_id == product_id]

    def __len__(self) -> int:
        return len(self.records)
