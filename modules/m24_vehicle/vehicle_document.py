"""M24 Vehicle / Transport — vehicle_document.

Purpose
-------
A vehicle document (RC, insurance, permit) with expiry.

Boundary
--------
* Document data + expiry.

Code → tests/modules/m24_vehicle/test_vehicle_document.py · 🔒 locked (M24).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class VehicleDocument:
    def __init__(self, document_id: str, vehicle_id: str, doc_type: str, *, expiry_date: Optional[DateLike] = None) -> None:
        if not document_id.strip():
            raise ValueError("VD-0001: document_id cannot be empty")
        if not vehicle_id.strip():
            raise ValueError("VD-0002: vehicle_id cannot be empty")
        if not doc_type.strip():
            raise ValueError("VD-0003: doc_type cannot be empty")
        self.document_id = document_id.strip()
        self.vehicle_id = vehicle_id.strip()
        self.doc_type = doc_type.strip()
        self.expiry_date = _coerce_date(expiry_date)

    def is_expired(self, now: Optional[DateLike] = None) -> bool:
        if self.expiry_date is None:
            return False
        today = _coerce_date(now) if now is not None else dt.date.today()
        return today >= self.expiry_date

    def to_dict(self) -> Dict[str, Any]:
        return {
            "document_id": self.document_id,
            "vehicle_id": self.vehicle_id,
            "doc_type": self.doc_type,
            "expiry_date": self.expiry_date.isoformat() if self.expiry_date else None,
        }
