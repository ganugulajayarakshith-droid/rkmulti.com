"""M15 Production & Processing — yield_tracking.

Purpose
-------
Tracks production yield: input -> output with yield percentage.

Boundary
--------
* Yield data. Quantity uses Decimal.

Code → tests/modules/m15_production/test_yield_tracking.py · 🔒 locked (M15).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import List, Optional


@dataclass
class YieldRecord:
    batch_id: str
    input_quantity: Decimal
    output_quantity: Decimal

    @property
    def yield_percent(self) -> Decimal:
        if self.input_quantity == 0:
            return Decimal("0")
        return (self.output_quantity / self.input_quantity) * Decimal("100")


class YieldTracking:
    def __init__(self) -> None:
        self.records: List[YieldRecord] = []

    def record(self, batch_id: str, input_quantity: object, output_quantity: object) -> YieldRecord:
        rec = YieldRecord(batch_id, Decimal(str(input_quantity)), Decimal(str(output_quantity)))
        self.records.append(rec)
        return rec

    def yield_for(self, batch_id: str) -> Optional[YieldRecord]:
        for rec in reversed(self.records):
            if rec.batch_id == batch_id:
                return rec
        return None

    def __len__(self) -> int:
        return len(self.records)
