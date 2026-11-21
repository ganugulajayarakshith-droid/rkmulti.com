"""M10 Weighing — weight_record.

Purpose
-------
Log of weight readings for an item, with latest lookup.

Boundary
--------
* Weight log. Weight uses Decimal.

Code → tests/modules/m10_weighing/test_weight_record.py · 🔒 locked (M10).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Dict, List, Optional


@dataclass
class WeightRecord:
    record_id: str
    item_ref: str
    weight: Decimal
    unit: str = "kg"
    scale_id: Optional[str] = None
    recorded_at: float = field(default_factory=time.time)


class WeightRecordLog:
    def __init__(self) -> None:
        self._records: Dict[str, List[WeightRecord]] = {}

    def record(self, item_ref: str, weight: object, *, unit: str = "kg", scale_id: Optional[str] = None) -> WeightRecord:
        value = Decimal(str(weight))
        if value < 0:
            raise ValueError("WR-0001: weight must be >= 0")
        rec = WeightRecord(uuid.uuid4().hex, item_ref, value, unit, scale_id)
        self._records.setdefault(item_ref, []).append(rec)
        return rec

    def records_for(self, item_ref: str) -> List[WeightRecord]:
        return list(self._records.get(item_ref, []))

    def latest(self, item_ref: str) -> Optional[WeightRecord]:
        records = self._records.get(item_ref)
        return records[-1] if records else None

    def __len__(self) -> int:
        return sum(len(v) for v in self._records.values())
