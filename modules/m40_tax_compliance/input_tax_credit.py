"""M40 Tax — input_tax_credit.

Purpose
-------
Tracks input tax credit claimed and utilized, reporting available ITC.

Boundary
--------
* ITC balance math only.

Code → tests/modules/m40_tax_compliance/test_input_tax_credit.py · 🔒 locked (M40).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict

_ZERO = Decimal("0")


class InputTaxCredit:
    """Claimed vs utilized input tax credit."""

    def __init__(self) -> None:
        self._claimed = _ZERO
        self._utilized = _ZERO

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"ITC-0001: invalid decimal {value!r}") from exc

    def claim(self, amount: object) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("ITC-0002: amount must be positive")
        self._claimed += amount_dec

    def utilize(self, amount: object) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("ITC-0002: amount must be positive")
        if amount_dec > self.available:
            raise ValueError("ITC-0003: exceeds available ITC")
        self._utilized += amount_dec

    @property
    def claimed(self) -> Decimal:
        return self._claimed

    @property
    def utilized(self) -> Decimal:
        return self._utilized

    @property
    def available(self) -> Decimal:
        return self._claimed - self._utilized

    def to_dict(self) -> Dict[str, Any]:
        return {
            "claimed": str(self._claimed),
            "utilized": str(self._utilized),
            "available": str(self.available),
        }
