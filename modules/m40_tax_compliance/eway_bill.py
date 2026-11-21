"""M40 Tax — eway_bill.

Purpose
-------
An e-way bill record with a value threshold check and lifecycle status.

Boundary
--------
* E-way bill data only.

Code → tests/modules/m40_tax_compliance/test_eway_bill.py · 🔒 locked (M40).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_STATUSES = {"generated", "cancelled", "expired"}


class EwayBill:
    """A goods movement e-way bill."""

    def __init__(
        self,
        supplier_id: str,
        recipient_id: str,
        value: object,
        *,
        threshold: object = "50000",
        status: str = "generated",
        bill_number: Optional[str] = None,
        generated_on: Optional[dt.date] = None,
    ) -> None:
        if not supplier_id.strip():
            raise ValueError("EWB-0001: supplier_id cannot be empty")
        if not recipient_id.strip():
            raise ValueError("EWB-0002: recipient_id cannot be empty")
        value_dec = self._dec(value)
        threshold_dec = self._dec(threshold)
        if value_dec <= 0:
            raise ValueError("EWB-0003: value must be positive")
        if threshold_dec < 0:
            raise ValueError("EWB-0004: threshold cannot be negative")
        if status not in _STATUSES:
            raise ValueError(f"EWB-0005: invalid status {status!r}")
        self.bill_number = bill_number or uuid.uuid4().hex
        self.supplier_id = supplier_id.strip()
        self.recipient_id = recipient_id.strip()
        self.value = value_dec
        self.threshold = threshold_dec
        self.status = status
        self.generated_on = generated_on or dt.date.today()

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"EWB-0006: invalid decimal {value!r}") from exc

    def requires_eway_bill(self) -> bool:
        return self.value >= self.threshold

    def cancel(self) -> None:
        self.status = "cancelled"

    def expire(self) -> None:
        self.status = "expired"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "bill_number": self.bill_number,
            "supplier_id": self.supplier_id,
            "recipient_id": self.recipient_id,
            "value": str(self.value),
            "threshold": str(self.threshold),
            "status": self.status,
            "generated_on": self.generated_on.isoformat(),
            "requires_eway_bill": self.requires_eway_bill(),
        }
