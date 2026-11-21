"""M58 Franchise Management — franchise_fee.

Purpose
-------
Ledger of franchisee fees (initial, royalty, marketing, renewal) with per-
franchisee and per-type totals.

Boundary
--------
* Ledger + totals. Money uses Decimal.

Code → tests/modules/m58_franchise/test_franchise_fee.py · 🔒 locked (M58).
"""

from __future__ import annotations

import datetime as dt
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import List, Optional

_VALID_FEE_TYPES = {"initial", "royalty", "marketing", "renewal", "other"}


@dataclass
class FeeRecord:
    franchise_id: str
    fee_type: str
    amount: Decimal
    reference: Optional[str] = None
    fee_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    at: str = field(default_factory=lambda: dt.datetime.now(dt.timezone.utc).isoformat())


class FranchiseFee:
    def __init__(self) -> None:
        self._fees: List[FeeRecord] = []

    def charge(self, franchise_id: str, fee_type: str, amount: object, *, reference: Optional[str] = None) -> FeeRecord:
        if not franchise_id.strip():
            raise ValueError("FEE-0001: franchise_id cannot be empty")
        if fee_type not in _VALID_FEE_TYPES:
            raise ValueError(f"FEE-0002: invalid fee_type {fee_type!r}")
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("FEE-0003: amount cannot be negative")
        record = FeeRecord(franchise_id.strip(), fee_type, value, reference)
        self._fees.append(record)
        return record

    def fees_for(self, franchise_id: str) -> List[FeeRecord]:
        return [fee for fee in self._fees if fee.franchise_id == franchise_id]

    def total_for(self, franchise_id: str) -> Decimal:
        return sum((fee.amount for fee in self.fees_for(franchise_id)), Decimal("0"))

    def total_by_type(self, fee_type: str) -> Decimal:
        return sum((fee.amount for fee in self._fees if fee.fee_type == fee_type), Decimal("0"))

    def __len__(self) -> int:
        return len(self._fees)
