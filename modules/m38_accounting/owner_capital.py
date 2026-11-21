"""M38 Accounting — owner_capital.

Purpose
-------
Owner capital contributions into the business.

Boundary
--------
* Capital contribution records only.

Code → tests/modules/m38_accounting/test_owner_capital.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_ZERO = Decimal("0")


class OwnerCapital:
    """Tracks owner capital contributions."""

    def __init__(self, owner_id: Optional[str] = None) -> None:
        self.owner_id = owner_id
        self._contributions: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"OC-0001: invalid decimal {value!r}") from exc

    def contribute(
        self,
        amount: object,
        *,
        on: Optional[dt.date] = None,
        reference: str = "",
    ) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("OC-0002: amount must be positive")
        self._contributions.append(
            {
                "id": uuid.uuid4().hex,
                "amount": str(amount_dec),
                "on": (on or dt.date.today()).isoformat(),
                "reference": reference,
            }
        )

    @property
    def total(self) -> Decimal:
        return sum((Decimal(c["amount"]) for c in self._contributions), _ZERO)

    def contributions(self) -> List[Dict[str, Any]]:
        return list(self._contributions)

    def to_dict(self) -> Dict[str, Any]:
        return {"owner_id": self.owner_id, "total": str(self.total), "contributions": list(self._contributions)}

    def __len__(self) -> int:
        return len(self._contributions)
