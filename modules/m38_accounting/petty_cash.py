"""M38 Accounting — petty_cash.

Purpose
-------
A petty cash float: replenish, spend, and track the running balance with a
transaction history.

Boundary
--------
* Petty cash data only.

Code → tests/modules/m38_accounting/test_petty_cash.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List

_ZERO = Decimal("0")


class PettyCash:
    """A small cash float for minor expenses."""

    def __init__(self, float_amount: object = "0") -> None:
        opening = self._dec(float_amount)
        if opening < 0:
            raise ValueError("PC-0001: float_amount cannot be negative")
        self._balance = opening
        self._transactions: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"PC-0002: invalid decimal {value!r}") from exc

    def replenish(self, amount: object) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("PC-0003: amount must be positive")
        self._balance += amount_dec
        self._transactions.append({"type": "replenish", "amount": str(amount_dec)})

    def spend(self, amount: object, reason: str) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("PC-0003: amount must be positive")
        if amount_dec > self._balance:
            raise ValueError("PC-0004: insufficient petty cash")
        self._balance -= amount_dec
        self._transactions.append(
            {"type": "spend", "amount": str(amount_dec), "reason": reason, "on": dt.date.today().isoformat()}
        )

    @property
    def balance(self) -> Decimal:
        return self._balance

    def transactions(self) -> List[Dict[str, Any]]:
        return list(self._transactions)

    def to_dict(self) -> Dict[str, Any]:
        return {"balance": str(self._balance), "transactions": list(self._transactions)}

    def __len__(self) -> int:
        return len(self._transactions)
