"""M17 Laundry Operations — laundry_batch.

Purpose
-------
A laundry batch grouping garments for processing.

Boundary
--------
* Batch data + status.

Code → tests/modules/m17_laundry/test_laundry_batch.py · 🔒 locked (M17).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]

_VALID_STATUS = {"created", "washing", "drying", "ironing", "completed"}


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class LaundryBatch:
    def __init__(self, batch_id: str, *, date: Optional[DateLike] = None, status: str = "created") -> None:
        if not batch_id.strip():
            raise ValueError("LB-0001: batch_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"LB-0002: invalid status {status!r}")
        self.batch_id = batch_id.strip()
        self.date = _coerce_date(date)
        self.status = status

    def set_status(self, status: str) -> None:
        if status not in _VALID_STATUS:
            raise ValueError(f"LB-0003: invalid status {status!r}")
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "batch_id": self.batch_id,
            "date": self.date.isoformat() if self.date else None,
            "status": self.status,
        }
