"""M02 Business Management — company.

Purpose
-------
Legal entity (firm / Pvt Ltd / LLP etc.) with CIN/registration details.
Separate from the operating BusinessProfile so one firm can own many
profiles.

Boundary
--------
* Reference data + validation. No business logic.

Code → tests/modules/m02_business/test_company.py · 🔒 locked (M02).
"""

from __future__ import annotations

import re
from typing import Any, Dict, Optional

_CIN_RE = re.compile(r"^[A-Za-z][0-9]{5}[A-Za-z]{2}[0-9]{4}[A-Za-z]{3}[0-9]{6}$")

_VALID_ENTITY_TYPES = {
    "proprietorship",
    "partnership",
    "llp",
    "private_limited",
    "public_limited",
    "one_person_company",
    "trust",
    "society",
}


def validate_cin(cin: str) -> bool:
    """True when ``cin`` is a structurally valid 21-character CIN."""
    if not isinstance(cin, str):
        return False
    return bool(_CIN_RE.match(cin.strip().upper()))


class Company:
    def __init__(
        self,
        legal_name: str,
        *,
        cin: Optional[str] = None,
        registration_number: Optional[str] = None,
        registration_date: Optional[str] = None,
        entity_type: str = "private_limited",
        registered_address: Optional[str] = None,
    ) -> None:
        if not legal_name.strip():
            raise ValueError("CMP-0001: legal_name cannot be empty")
        if entity_type not in _VALID_ENTITY_TYPES:
            raise ValueError(f"CMP-0002: invalid entity_type {entity_type!r}")
        if cin is not None:
            cin = cin.strip().upper()
            if not validate_cin(cin):
                raise ValueError(f"CMP-0003: invalid CIN {cin!r}")
        self.legal_name = legal_name.strip()
        self.cin = cin
        self.registration_number = (
            registration_number.strip() if registration_number else None
        )
        self.registration_date = registration_date
        self.entity_type = entity_type
        self.registered_address = registered_address

    @property
    def is_registered(self) -> bool:
        return bool(self.cin or self.registration_number)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "legal_name": self.legal_name,
            "cin": self.cin,
            "registration_number": self.registration_number,
            "registration_date": self.registration_date,
            "entity_type": self.entity_type,
            "registered_address": self.registered_address,
        }
