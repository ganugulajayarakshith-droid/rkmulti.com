"""M52 Support — consent.

Purpose
-------
Consent record (DPDP Act 2023) for a purpose: grant/revoke and expiry.

Boundary
--------
* Consent record + status only. No data storage (see M04).

Code → tests/modules/m52_support/test_consent.py · 🔒 locked (M52).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional


class Consent:
    """A purpose-scoped consent record."""

    def __init__(self, customer_id: str, purpose: str, *, granted: bool = False, expiry: Optional[dt.date] = None) -> None:
        if not customer_id.strip():
            raise ValueError("CON-0001: customer_id cannot be empty")
        if not purpose.strip():
            raise ValueError("CON-0002: purpose cannot be empty")
        self.consent_id = uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.purpose = purpose.strip()
        self.granted = granted
        self.expiry = expiry

    def grant(self) -> None:
        self.granted = True

    def revoke(self) -> None:
        self.granted = False

    def is_active(self, on: dt.date) -> bool:
        return self.granted and (self.expiry is None or on <= self.expiry)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "consent_id": self.consent_id,
            "customer_id": self.customer_id,
            "purpose": self.purpose,
            "granted": self.granted,
            "expiry": self.expiry.isoformat() if self.expiry else None,
        }
