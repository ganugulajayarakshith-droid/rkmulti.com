"""M38 Accounting — customer_ledger.

Purpose
-------
Per-customer accounts receivable: sales increase what is owed to us, payments
decrease it.

Boundary
--------
* Customer receivable balances only.

Code → tests/modules/m38_accounting/test_customer_ledger.py · 🔒 locked (M38).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List

_ZERO = Decimal("0")


class CustomerLedger:
    """Accounts receivable per customer."""

    def __init__(self) -> None:
        self._balances: Dict[str, Decimal] = {}

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CL-0001: invalid decimal {value!r}") from exc

    @staticmethod
    def _require_id(customer_id: str) -> str:
        if not customer_id.strip():
            raise ValueError("CL-0002: customer_id cannot be empty")
        return customer_id.strip()

    def record_sale(self, customer_id: str, amount: object) -> None:
        cid = self._require_id(customer_id)
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("CL-0003: amount must be positive")
        self._balances[cid] = self._balances.get(cid, _ZERO) + amount_dec

    def record_payment(self, customer_id: str, amount: object) -> None:
        cid = self._require_id(customer_id)
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("CL-0003: amount must be positive")
        self._balances[cid] = self._balances.get(cid, _ZERO) - amount_dec

    def balance(self, customer_id: str) -> Decimal:
        return self._balances.get(self._require_id(customer_id), _ZERO)

    def customers(self) -> List[str]:
        return list(self._balances.keys())

    def to_dict(self) -> Dict[str, Any]:
        return {cid: str(balance) for cid, balance in self._balances.items()}

    def __len__(self) -> int:
        return len(self._balances)
