"""M47 Equipment — depreciation.

Purpose
-------
Straight-line depreciation: annual charge and book value over useful life.

Boundary
--------
* Depreciation math only. No journal posting (see M38).

Code → tests/modules/m47_equipment/test_depreciation.py · 🔒 locked (M47).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict


class Depreciation:
    """Straight-line depreciation schedule."""

    def __init__(self, cost: object, salvage: object, useful_life_years: int) -> None:
        cost_dec = self._dec(cost)
        salvage_dec = self._dec(salvage)
        if cost_dec < 0:
            raise ValueError("DEP-0001: cost cannot be negative")
        if salvage_dec < 0 or salvage_dec > cost_dec:
            raise ValueError("DEP-0002: salvage must be between 0 and cost")
        if useful_life_years <= 0:
            raise ValueError("DEP-0003: useful_life_years must be positive")
        self.cost = cost_dec
        self.salvage = salvage_dec
        self.useful_life_years = useful_life_years

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"DEP-0004: invalid decimal {value!r}") from exc

    @property
    def annual_depreciation(self) -> Decimal:
        return (self.cost - self.salvage) / self.useful_life_years

    def book_value(self, years: int) -> Decimal:
        if years < 0:
            raise ValueError("DEP-0005: years cannot be negative")
        accumulated = self.annual_depreciation * min(years, self.useful_life_years)
        return max(self.salvage, self.cost - accumulated)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "cost": str(self.cost),
            "salvage": str(self.salvage),
            "useful_life_years": self.useful_life_years,
            "annual_depreciation": str(self.annual_depreciation),
        }
