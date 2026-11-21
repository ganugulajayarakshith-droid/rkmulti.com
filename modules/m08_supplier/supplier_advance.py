"""M08 Supplier / Procurement — supplier_advance.

Purpose
-------
Advance payment made to a supplier, trackable and adjustable against
later purchases.

Boundary
--------
* Data + balance. Money uses Decimal.

Code → tests/modules/m08_supplier/test_supplier_advance.py · 🔒 locked (M08).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

_VALID_STATUS = {"open", "adjusted", "settled", "refunded"}

DateLike = Union[dt.date, str]


class SupplierAdvance:
    def __init__(
        self,
        advance_id: str,
        supplier_id: str,
        amount: object,
        *,
        date: Optional[DateLike] = None,
        status: str = "open",
    ) -> None:
        if not advance_id.strip():
            raise ValueError("ADV-0001: advance_id cannot be empty")
        if not supplier_id.strip():
            raise ValueError("ADV-0002: supplier_id cannot be empty")
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("ADV-0003: amount must be >= 0")
        if status not in _VALID_STATUS:
            raise ValueError(f"ADV-0004: invalid status {status!r}")
        self.advance_id = advance_id.strip()
        self.supplier_id = supplier_id.strip()
        self.amount = value
        self.date = date
        self.status = status
        self.adjusted = Decimal("0")

    @property
    def outstanding(self) -> Decimal:
        return self.amount - self.adjusted

    def adjust(self, amount: object) -> Decimal:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("ADV-0005: adjust amount must be >= 0")
        if self.outstanding - value < 0:
            raise ValueError("ADV-0006: adjustment exceeds outstanding")
        self.adjusted += value
        if self.outstanding == 0:
            self.status = "settled"
        return self.outstanding

    def to_dict(self) -> Dict[str, Any]:
        return {
            "advance_id": self.advance_id,
            "supplier_id": self.supplier_id,
            "amount": str(self.amount),
            "adjusted": str(self.adjusted),
            "outstanding": str(self.outstanding),
            "status": self.status,
        }
