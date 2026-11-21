"""M17 Laundry Operations — damage_claim.

Purpose
-------
A damage claim for a garment with compensation amount.

Boundary
--------
* Claim data. Money uses Decimal.

Code → tests/modules/m17_laundry/test_damage_claim.py · 🔒 locked (M17).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_STATUS = {"open", "resolved", "rejected"}


class DamageClaim:
    def __init__(self, claim_id: str, garment_id: str, amount: object, *, reason: str = "", status: str = "open") -> None:
        if not claim_id.strip():
            raise ValueError("DC-0001: claim_id cannot be empty")
        if not garment_id.strip():
            raise ValueError("DC-0002: garment_id cannot be empty")
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("DC-0003: amount must be >= 0")
        if status not in _VALID_STATUS:
            raise ValueError(f"DC-0004: invalid status {status!r}")
        self.claim_id = claim_id.strip()
        self.garment_id = garment_id.strip()
        self.amount = value
        self.reason = reason
        self.status = status

    def resolve(self) -> None:
        self.status = "resolved"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "claim_id": self.claim_id,
            "garment_id": self.garment_id,
            "amount": str(self.amount),
            "status": self.status,
        }
