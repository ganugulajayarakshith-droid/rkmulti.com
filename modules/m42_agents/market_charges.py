"""M42 Agents — market_charges.

Purpose
-------
Mandi/market charges (loading, unloading, commission, toll) on a transaction,
with per-line tagging and totals.

Boundary
--------
* Market charge data + totals only.

Code → tests/modules/m42_agents/test_market_charges.py · 🔒 locked (M42).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine

_ZERO = Decimal("0")


class MarketCharges:
    """A collection of market charges."""

    def __init__(self) -> None:
        self._charges: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"MKC-0001: invalid decimal {value!r}") from exc

    def add_charge(
        self,
        name: str,
        amount: object,
        *,
        business_line: Optional[str] = None,
        on: Optional[dt.date] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("MKC-0002: name cannot be empty")
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("MKC-0003: amount must be positive")
        self._charges.append(
            {
                "id": uuid.uuid4().hex,
                "name": name.strip(),
                "amount": str(amount_dec),
                "business_line": BusinessLine.parse(business_line).value if business_line else None,
                "on": (on or dt.date.today()).isoformat(),
            }
        )

    @property
    def total(self) -> Decimal:
        return sum((Decimal(c["amount"]) for c in self._charges), _ZERO)

    def charges(self) -> List[Dict[str, Any]]:
        return list(self._charges)

    def to_dict(self) -> Dict[str, Any]:
        return {"total": str(self.total), "charges": list(self._charges)}

    def __len__(self) -> int:
        return len(self._charges)
