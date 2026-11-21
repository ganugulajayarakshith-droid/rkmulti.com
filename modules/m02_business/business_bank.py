"""M02 Business Management — business_bank.

Purpose
-------
Business bank account reference (holder, bank, IFSC, UPI, account type).
Full account numbers are never exposed via ``to_dict``; a masked form is
provided instead.

Boundary
--------
* Reference data + validation. No payment/money logic.

Code → tests/modules/m02_business/test_business_bank.py · 🔒 locked (M02).
"""

from __future__ import annotations

import re
from typing import Any, Dict, Optional

_IFSC_RE = re.compile(r"^[A-Z]{4}0[A-Z0-9]{6}$")
_VALID_TYPES = {"savings", "current", "overdraft", "cash_credit"}


class BusinessBank:
    def __init__(
        self,
        bank_name: str,
        *,
        account_holder: Optional[str] = None,
        account_number: Optional[str] = None,
        ifsc: Optional[str] = None,
        upi_id: Optional[str] = None,
        branch: Optional[str] = None,
        account_type: str = "current",
    ) -> None:
        if not bank_name.strip():
            raise ValueError("BK-0001: bank_name cannot be empty")
        if ifsc is not None:
            ifsc = ifsc.strip().upper()
            if not _IFSC_RE.match(ifsc):
                raise ValueError(f"BK-0002: invalid IFSC {ifsc!r}")
        if upi_id is not None and "@" not in upi_id:
            raise ValueError("BK-0003: upi_id must contain '@'")
        if account_type not in _VALID_TYPES:
            raise ValueError(f"BK-0004: invalid account_type {account_type!r}")
        self.bank_name = bank_name.strip()
        self.account_holder = account_holder.strip() if account_holder else None
        self.account_number = account_number.strip() if account_number else None
        self.ifsc = ifsc
        self.upi_id = upi_id.strip() if upi_id else None
        self.branch = branch
        self.account_type = account_type

    @property
    def masked_account(self) -> Optional[str]:
        if not self.account_number:
            return None
        if len(self.account_number) <= 4:
            return "*" * len(self.account_number)
        return "X" * (len(self.account_number) - 4) + self.account_number[-4:]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "bank_name": self.bank_name,
            "account_holder": self.account_holder,
            "account_number": self.masked_account,
            "ifsc": self.ifsc,
            "upi_id": self.upi_id,
            "branch": self.branch,
            "account_type": self.account_type,
        }
