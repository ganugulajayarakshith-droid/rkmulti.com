"""M44 Reconciliation — payment_bank_match.

Purpose
-------
Matches payments against bank transactions by reference and amount, reporting
matched and unmatched records.

Boundary
--------
* Payment↔bank matching only.

Code → tests/modules/m44_reconciliation/test_payment_bank_match.py · 🔒 locked (M44).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List


class PaymentBankMatch:
    """Matches payments to bank transactions."""

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"PBM-0001: invalid decimal {value!r}") from exc

    def match(self, payments: List[Dict[str, Any]], bank_transactions: List[Dict[str, Any]]) -> Dict[str, Any]:
        bank_by_ref: Dict[str, Dict[str, Any]] = {t["reference"]: t for t in bank_transactions}
        matched: List[Dict[str, Any]] = []
        unmatched_payments: List[Dict[str, Any]] = []
        for payment in payments:
            bank = bank_by_ref.get(payment["reference"])
            if bank is not None and self._dec(payment["amount"]) == self._dec(bank["amount"]):
                matched.append({"payment": payment, "bank_transaction": bank})
            else:
                unmatched_payments.append(payment)
        matched_refs = {m["bank_transaction"]["reference"] for m in matched}
        unmatched_bank = [t for t in bank_transactions if t["reference"] not in matched_refs]
        return {
            "matched": matched,
            "unmatched_payments": unmatched_payments,
            "unmatched_bank": unmatched_bank,
        }
