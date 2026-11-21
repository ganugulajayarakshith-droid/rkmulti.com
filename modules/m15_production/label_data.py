"""M15 Production & Processing — label_data.

Purpose
-------
Label data for a finished product pack (dates, weight, barcode).

Boundary
--------
* Label data. Weight uses Decimal.

Code → tests/modules/m15_production/test_label_data.py · 🔒 locked (M15).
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


class LabelData:
    def __init__(
        self,
        batch_id: str,
        product_id: str,
        *,
        produced_date: Optional[DateLike] = None,
        expiry_date: Optional[DateLike] = None,
        net_weight: Optional[object] = None,
        barcode: str = "",
    ) -> None:
        if not batch_id.strip():
            raise ValueError("LBL-0001: batch_id cannot be empty")
        if not product_id.strip():
            raise ValueError("LBL-0002: product_id cannot be empty")
        self.batch_id = batch_id.strip()
        self.product_id = product_id.strip()
        self.produced_date = _coerce_date(produced_date)
        self.expiry_date = _coerce_date(expiry_date)
        self.net_weight = Decimal(str(net_weight)) if net_weight is not None else None
        self.barcode = barcode

    def to_dict(self) -> Dict[str, Any]:
        return {
            "batch_id": self.batch_id,
            "product_id": self.product_id,
            "produced_date": self.produced_date.isoformat() if self.produced_date else None,
            "expiry_date": self.expiry_date.isoformat() if self.expiry_date else None,
            "net_weight": str(self.net_weight) if self.net_weight is not None else None,
            "barcode": self.barcode,
        }
