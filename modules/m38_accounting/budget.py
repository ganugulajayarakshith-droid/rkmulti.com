"""M38 Accounting — budget.

Purpose
-------
A budget with per-category budgeted amounts and actuals, reporting variance
(budget minus actual).

Boundary
--------
* Budget data + variance math only.

Code → tests/modules/m38_accounting/test_budget.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_ZERO = Decimal("0")


class Budget:
    """Budgeted vs actual amounts per key."""

    def __init__(
        self,
        name: str,
        *,
        period_start: Optional[dt.date] = None,
        period_end: Optional[dt.date] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("BDG-0001: name cannot be empty")
        self.name = name.strip()
        self.period_start = period_start
        self.period_end = period_end
        self._budgeted: Dict[str, Decimal] = {}
        self._actual: Dict[str, Decimal] = {}

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"BDG-0002: invalid decimal {value!r}") from exc

    @staticmethod
    def _require_key(key: str) -> str:
        if not key.strip():
            raise ValueError("BDG-0003: key cannot be empty")
        return key.strip()

    def set_budget(self, key: str, amount: object) -> None:
        k = self._require_key(key)
        amount_dec = self._dec(amount)
        if amount_dec < 0:
            raise ValueError("BDG-0004: amount cannot be negative")
        self._budgeted[k] = amount_dec

    def set_actual(self, key: str, amount: object) -> None:
        k = self._require_key(key)
        amount_dec = self._dec(amount)
        if amount_dec < 0:
            raise ValueError("BDG-0004: amount cannot be negative")
        self._actual[k] = amount_dec

    def budgeted(self, key: str) -> Decimal:
        return self._budgeted.get(self._require_key(key), _ZERO)

    def actual(self, key: str) -> Decimal:
        return self._actual.get(self._require_key(key), _ZERO)

    def variance(self, key: str) -> Decimal:
        return self.budgeted(key) - self.actual(key)

    def keys(self) -> List[str]:
        return sorted(set(self._budgeted) | set(self._actual))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "period_start": self.period_start.isoformat() if self.period_start else None,
            "period_end": self.period_end.isoformat() if self.period_end else None,
            "items": {
                k: {
                    "budgeted": str(self.budgeted(k)),
                    "actual": str(self.actual(k)),
                    "variance": str(self.variance(k)),
                }
                for k in self.keys()
            },
        }
