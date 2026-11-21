"""M38 Accounting — drawings.

Purpose
-------
Owner withdrawals (drawings) from the business.

Boundary
--------
* Drawing records only.

Code → tests/modules/m38_accounting/test_drawings.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_ZERO = Decimal("0")


class Drawings:
    """Tracks owner withdrawals."""

    def __init__(self, owner_id: Optional[str] = None) -> None:
        self.owner_id = owner_id
        self._withdrawals: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"DR-0001: invalid decimal {value!r}") from exc

    def withdraw(
        self,
        amount: object,
        *,
        on: Optional[dt.date] = None,
        reference: str = "",
    ) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("DR-0002: amount must be positive")
        self._withdrawals.append(
            {
                "id": uuid.uuid4().hex,
                "amount": str(amount_dec),
                "on": (on or dt.date.today()).isoformat(),
                "reference": reference,
            }
        )

    @property
    def total(self) -> Decimal:
        return sum((Decimal(w["amount"]) for w in self._withdrawals), _ZERO)

    def withdrawals(self) -> List[Dict[str, Any]]:
        return list(self._withdrawals)

    def to_dict(self) -> Dict[str, Any]:
        return {"owner_id": self.owner_id, "total": str(self.total), "withdrawals": list(self._withdrawals)}

    def __len__(self) -> int:
        return len(self._withdrawals)
