"""M38 Accounting — day_close.

Purpose
-------
Day-end closing: sums cash sales and cash payments into expected cash, compares
against the physically counted cash, and reports variance.

Boundary
--------
* Day-close reconciliation only.

Code → tests/modules/m38_accounting/test_day_close.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_ZERO = Decimal("0")


class DayClose:
    """Reconciles a day's cash."""

    def __init__(self, on: Optional[dt.date] = None) -> None:
        self.on = on or dt.date.today()
        self.cash_sales = _ZERO
        self.cash_payments = _ZERO
        self.actual_cash: Optional[Decimal] = None
        self.status = "open"

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"DC-0001: invalid decimal {value!r}") from exc

    def record_cash_sale(self, amount: object) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("DC-0002: amount must be positive")
        self.cash_sales += amount_dec

    def record_cash_payment(self, amount: object) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("DC-0002: amount must be positive")
        self.cash_payments += amount_dec

    def set_actual_cash(self, amount: object) -> None:
        self.actual_cash = self._dec(amount)

    @property
    def expected_cash(self) -> Decimal:
        return self.cash_sales - self.cash_payments

    @property
    def variance(self) -> Optional[Decimal]:
        if self.actual_cash is None:
            return None
        return self.actual_cash - self.expected_cash

    @property
    def is_balanced(self) -> bool:
        return self.variance is not None and self.variance == 0

    def close(self) -> None:
        self.status = "closed"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "on": self.on.isoformat(),
            "status": self.status,
            "cash_sales": str(self.cash_sales),
            "cash_payments": str(self.cash_payments),
            "expected_cash": str(self.expected_cash),
            "actual_cash": str(self.actual_cash) if self.actual_cash is not None else None,
            "variance": str(self.variance) if self.variance is not None else None,
            "is_balanced": self.is_balanced,
        }
