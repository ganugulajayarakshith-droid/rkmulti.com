"""M38 Accounting — supplier_ledger.

Purpose
-------
Per-supplier accounts payable: purchases increase what we owe, payments
decrease it.

Boundary
--------
* Supplier payable balances only.

Code → tests/modules/m38_accounting/test_supplier_ledger.py · 🔒 locked (M38).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List

_ZERO = Decimal("0")


class SupplierLedger:
    """Accounts payable per supplier."""

    def __init__(self) -> None:
        self._balances: Dict[str, Decimal] = {}

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"SL-0001: invalid decimal {value!r}") from exc

    @staticmethod
    def _require_id(supplier_id: str) -> str:
        if not supplier_id.strip():
            raise ValueError("SL-0002: supplier_id cannot be empty")
        return supplier_id.strip()

    def record_purchase(self, supplier_id: str, amount: object) -> None:
        sid = self._require_id(supplier_id)
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("SL-0003: amount must be positive")
        self._balances[sid] = self._balances.get(sid, _ZERO) + amount_dec

    def record_payment(self, supplier_id: str, amount: object) -> None:
        sid = self._require_id(supplier_id)
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("SL-0003: amount must be positive")
        self._balances[sid] = self._balances.get(sid, _ZERO) - amount_dec

    def balance(self, supplier_id: str) -> Decimal:
        return self._balances.get(self._require_id(supplier_id), _ZERO)

    def suppliers(self) -> List[str]:
        return list(self._balances.keys())

    def to_dict(self) -> Dict[str, Any]:
        return {sid: str(balance) for sid, balance in self._balances.items()}

    def __len__(self) -> int:
        return len(self._balances)
