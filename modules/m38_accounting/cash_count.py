"""M38 Accounting — cash_count.

Purpose
-------
A physical cash count record compared against an expected amount, with a
variance (overage/shortage).

Boundary
--------
* Cash count data only.

Code → tests/modules/m38_accounting/test_cash_count.py · 🔒 locked (M38).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict


class CashCount:
    """Physical cash counted vs expected."""

    def __init__(self, expected: object, counted: object, *, note: str = "") -> None:
        self.expected = self._dec(expected)
        self.counted = self._dec(counted)
        self.note = note

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CCT-0001: invalid decimal {value!r}") from exc

    @property
    def variance(self) -> Decimal:
        return self.counted - self.expected

    @property
    def is_balanced(self) -> bool:
        return self.variance == 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "expected": str(self.expected),
            "counted": str(self.counted),
            "variance": str(self.variance),
            "is_balanced": self.is_balanced,
            "note": self.note,
        }
