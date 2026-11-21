"""M16 Water Operations — water_batch_record.

Purpose
-------
A water production batch record with TDS/pH and compliance check.

Boundary
--------
* Batch data + compliance. Values use Decimal.

Code → tests/modules/m16_water/test_water_batch_record.py · 🔒 locked (M16).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class WaterBatchRecord:
    def __init__(
        self,
        batch_id: str,
        water_type: str,
        *,
        date: Optional[DateLike] = None,
        source_id: Optional[str] = None,
        quantity_litres: Optional[object] = None,
        tds: Optional[object] = None,
        ph: Optional[object] = None,
    ) -> None:
        if not batch_id.strip():
            raise ValueError("WBR-0001: batch_id cannot be empty")
        if not water_type.strip():
            raise ValueError("WBR-0002: water_type cannot be empty")
        self.batch_id = batch_id.strip()
        self.water_type = water_type.strip()
        self.date = _coerce_date(date)
        self.source_id = source_id
        self.quantity_litres = Decimal(str(quantity_litres)) if quantity_litres is not None else None
        self.tds = Decimal(str(tds)) if tds is not None else None
        self.ph = Decimal(str(ph)) if ph is not None else None

    def is_compliant(self, tds_max: object, ph_min: object, ph_max: object) -> bool:
        if self.tds is None or self.ph is None:
            return False
        return self.tds <= Decimal(str(tds_max)) and Decimal(str(ph_min)) <= self.ph <= Decimal(str(ph_max))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "batch_id": self.batch_id,
            "water_type": self.water_type,
            "date": self.date.isoformat() if self.date else None,
            "tds": str(self.tds) if self.tds is not None else None,
            "ph": str(self.ph) if self.ph is not None else None,
        }
