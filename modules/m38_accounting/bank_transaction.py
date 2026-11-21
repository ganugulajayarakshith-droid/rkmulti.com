"""M38 Accounting — bank_transaction.

Purpose
-------
A bank transaction record (deposit, withdrawal, transfer) for reconciliation
with the bank statement.

Boundary
--------
* Bank transaction data only.

Code → tests/modules/m38_accounting/test_bank_transaction.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_TXN_TYPES = {"deposit", "withdrawal", "transfer"}


class BankTransaction:
    """A single bank transaction."""

    def __init__(
        self,
        amount: object,
        txn_type: str,
        *,
        bank_account: str = "primary",
        reference: str = "",
        on: Optional[dt.date] = None,
        transaction_id: Optional[str] = None,
    ) -> None:
        if txn_type not in _TXN_TYPES:
            raise ValueError(f"BT-0001: invalid txn_type {txn_type!r}")
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("BT-0002: amount must be positive")
        if not bank_account.strip():
            raise ValueError("BT-0003: bank_account cannot be empty")
        self.transaction_id = transaction_id or uuid.uuid4().hex
        self.amount = amount_dec
        self.txn_type = txn_type
        self.bank_account = bank_account.strip()
        self.reference = reference
        self.on = on or dt.date.today()

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"BT-0004: invalid decimal {value!r}") from exc

    def to_dict(self) -> Dict[str, Any]:
        return {
            "transaction_id": self.transaction_id,
            "amount": str(self.amount),
            "txn_type": self.txn_type,
            "bank_account": self.bank_account,
            "reference": self.reference,
            "on": self.on.isoformat(),
        }
