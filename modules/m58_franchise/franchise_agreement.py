"""M58 Franchise Management — franchise_agreement.

Purpose
-------
The franchise agreement between franchisor and franchisee: royalty rate,
upfront fee, term, renewal, and status.

Boundary
--------
* Agreement data + validity checks. Money/rates use Decimal.

Code → tests/modules/m58_franchise/test_franchise_agreement.py · 🔒 locked (M58).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

_VALID_STATUS = {"draft", "active", "expired", "terminated"}

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class FranchiseAgreement:
    def __init__(
        self,
        agreement_id: str,
        franchise_id: str,
        *,
        royalty_rate: object,
        upfront_fee: object = "0",
        start_date: Optional[DateLike] = None,
        end_date: Optional[DateLike] = None,
        renewal_term_months: int = 0,
        status: str = "draft",
    ) -> None:
        if not agreement_id.strip():
            raise ValueError("FAG-0001: agreement_id cannot be empty")
        if not franchise_id.strip():
            raise ValueError("FAG-0002: franchise_id cannot be empty")
        rate = Decimal(str(royalty_rate))
        if rate < 0 or rate > 100:
            raise ValueError("FAG-0003: royalty_rate must be between 0 and 100")
        fee = Decimal(str(upfront_fee))
        if fee < 0:
            raise ValueError("FAG-0004: upfront_fee cannot be negative")
        if status not in _VALID_STATUS:
            raise ValueError(f"FAG-0005: invalid status {status!r}")
        if renewal_term_months < 0:
            raise ValueError("FAG-0006: renewal_term_months cannot be negative")
        self.agreement_id = agreement_id.strip()
        self.franchise_id = franchise_id.strip()
        self.royalty_rate = rate
        self.upfront_fee = fee
        self.start_date = _coerce_date(start_date)
        self.end_date = _coerce_date(end_date)
        self.renewal_term_months = renewal_term_months
        self.status = status

    def is_active_on(self, on: Optional[DateLike] = None) -> bool:
        if self.status != "active":
            return False
        today = _coerce_date(on) or dt.date.today()
        if self.start_date and today < self.start_date:
            return False
        if self.end_date and today > self.end_date:
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "agreement_id": self.agreement_id,
            "franchise_id": self.franchise_id,
            "royalty_rate": str(self.royalty_rate),
            "upfront_fee": str(self.upfront_fee),
            "start_date": self.start_date.isoformat() if self.start_date else None,
            "end_date": self.end_date.isoformat() if self.end_date else None,
            "renewal_term_months": self.renewal_term_months,
            "status": self.status,
        }
