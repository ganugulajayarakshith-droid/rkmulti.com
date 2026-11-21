"""M08 Supplier / Procurement — purchase_payment.

Purpose
-------
Payment recorded against a purchase (cash, bank, UPI).

Boundary
--------
* Data only. Money uses Decimal.

Code → tests/modules/m08_supplier/test_purchase_payment.py · 🔒 locked (M08).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

_VALID_METHODS = {"cash", "bank_transfer", "upi", "cheque", "credit"}

DateLike = Union[dt.date, str]


class PurchasePayment:
    def __init__(
        self,
        payment_id: str,
        purchase_id: str,
        supplier_id: str,
        amount: object,
        *,
        date: Optional[DateLike] = None,
        method: str = "cash",
    ) -> None:
        if not payment_id.strip():
            raise ValueError("PAY-0001: payment_id cannot be empty")
        if not purchase_id.strip():
            raise ValueError("PAY-0002: purchase_id cannot be empty")
        if not supplier_id.strip():
            raise ValueError("PAY-0003: supplier_id cannot be empty")
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("PAY-0004: amount must be >= 0")
        if method not in _VALID_METHODS:
            raise ValueError(f"PAY-0005: invalid method {method!r}")
        self.payment_id = payment_id.strip()
        self.purchase_id = purchase_id.strip()
        self.supplier_id = supplier_id.strip()
        self.amount = value
        self.date = date
        self.method = method

    def to_dict(self) -> Dict[str, Any]:
        return {
            "payment_id": self.payment_id,
            "purchase_id": self.purchase_id,
            "supplier_id": self.supplier_id,
            "amount": str(self.amount),
            "date": self.date,
            "method": self.method,
        }
