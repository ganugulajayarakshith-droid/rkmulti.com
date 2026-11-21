"""M02 Business Management — business_profile.

Purpose
-------
Top-level business profile: identity, legal name, entity type, currency,
status, and the set of business lines it operates.

Boundary
--------
* Reference data + light validation. No pricing/stock/process logic.
* business_line values validated against BusinessLine.

Code → tests/modules/m02_business/test_business_profile.py · 🔒 locked (M02).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine

_VALID_TYPES = {
    "proprietorship",
    "partnership",
    "llp",
    "private_limited",
    "public_limited",
    "one_person_company",
    "trust",
    "society",
}
_VALID_STATUS = {"active", "inactive", "suspended"}


class BusinessProfile:
    def __init__(
        self,
        business_name: str,
        *,
        legal_name: Optional[str] = None,
        profile_type: str = "proprietorship",
        business_lines: Optional[List[str]] = None,
        currency: str = "INR",
        status: str = "active",
        contact_email: Optional[str] = None,
        contact_phone: Optional[str] = None,
    ) -> None:
        if not business_name.strip():
            raise ValueError("BP-0001: business_name cannot be empty")
        if profile_type not in _VALID_TYPES:
            raise ValueError(f"BP-0002: invalid profile_type {profile_type!r}")
        if status not in _VALID_STATUS:
            raise ValueError(f"BP-0003: invalid status {status!r}")
        currency = currency.strip().upper()
        if len(currency) != 3:
            raise ValueError("BP-0004: currency must be a 3-letter code")
        self.business_name = business_name.strip()
        self.legal_name = legal_name.strip() if legal_name else None
        self.profile_type = profile_type
        self.currency = currency
        self.status = status
        self.contact_email = contact_email
        self.contact_phone = contact_phone
        self.business_lines: List[str] = []
        for line in business_lines or []:
            self.add_business_line(line)

    def add_business_line(self, value: str) -> str:
        member = BusinessLine.parse(value)
        canonical = member.value
        if canonical not in self.business_lines:
            self.business_lines.append(canonical)
        return canonical

    def remove_business_line(self, value: str) -> bool:
        member = BusinessLine.from_value(value)
        if member is None or member.value not in self.business_lines:
            return False
        self.business_lines.remove(member.value)
        return True

    @property
    def is_multi_business(self) -> bool:
        return len(self.business_lines) > 1

    @property
    def is_active(self) -> bool:
        return self.status == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "business_name": self.business_name,
            "legal_name": self.legal_name,
            "profile_type": self.profile_type,
            "currency": self.currency,
            "status": self.status,
            "contact_email": self.contact_email,
            "contact_phone": self.contact_phone,
            "business_lines": list(self.business_lines),
        }
