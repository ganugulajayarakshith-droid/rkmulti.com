"""M40 Tax — tds_record.

Purpose
-------
A TDS deduction record with rate and section, computing the TDS amount.

Boundary
--------
* TDS record + amount math only.

Code → tests/modules/m40_tax_compliance/test_tds_record.py · 🔒 locked (M40).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional


class TdsRecord:
    """One TDS deduction."""

    def __init__(
        self,
        party_id: str,
        amount: object,
        tds_rate: object,
        *,
        section: str = "194C",
        on: Optional[dt.date] = None,
        record_id: Optional[str] = None,
    ) -> None:
        if not party_id.strip():
            raise ValueError("TDS-0001: party_id cannot be empty")
        amount_dec = self._dec(amount)
        rate_dec = self._dec(tds_rate)
        if amount_dec <= 0:
            raise ValueError("TDS-0002: amount must be positive")
        if rate_dec < 0:
            raise ValueError("TDS-0003: tds_rate cannot be negative")
        self.record_id = record_id or uuid.uuid4().hex
        self.party_id = party_id.strip()
        self.amount = amount_dec
        self.tds_rate = rate_dec
        self.section = section.strip() or "194C"
        self.on = on or dt.date.today()

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"TDS-0004: invalid decimal {value!r}") from exc

    @property
    def tds_amount(self) -> Decimal:
        return (self.amount * self.tds_rate / Decimal("100")).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "record_id": self.record_id,
            "party_id": self.party_id,
            "amount": str(self.amount),
            "tds_rate": str(self.tds_rate),
            "section": self.section,
            "tds_amount": str(self.tds_amount),
            "on": self.on.isoformat(),
        }
