"""M14 Payment — payment_method.

Purpose
-------
Supported payment methods.

Boundary
--------
* Reference data only.

Code → tests/modules/m14_payment/test_payment_method.py · 🔒 locked (M14).
"""

from __future__ import annotations

from enum import Enum
from typing import List, Optional


class PaymentMethod(str, Enum):
    CASH = "cash"
    COD = "cod"
    UPI = "upi"
    CARD = "card"
    BANK_TRANSFER = "bank_transfer"
    WALLET = "wallet"
    CREDIT = "credit"
    RAZORPAY = "razorpay"

    @classmethod
    def from_value(cls, value: object) -> Optional["PaymentMethod"]:
        if isinstance(value, PaymentMethod):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "PaymentMethod":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"PM-0001: unknown method {value!r}")
        return member

    @classmethod
    def all_values(cls) -> List[str]:
        return [m.value for m in cls]
