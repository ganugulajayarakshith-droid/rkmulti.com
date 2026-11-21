"""M31 Personal Commerce Brain — memory_consent.

Purpose
-------
Consent records for customer personal / memory data (DPDP Act 2023).
Personal, voice, health and location data is only stored or read after an
explicit, revocable grant recorded here.

Boundary
--------
* Consent data + grant / revoke / check logic only.
* No memory content, no purchase data, no prediction logic here.

Code → tests/modules/m31_commerce_brain/test_memory_consent.py · 🔒 locked (M31).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, List, Optional

VALID_SCOPES = {
    "purchase_history",
    "preferences",
    "consumption",
    "location",
    "voice",
    "health",
}

VALID_STATUSES = {"pending", "granted", "denied", "revoked"}


class MemoryConsent:
    """A single, revocable consent grant for one customer + scope."""

    def __init__(
        self,
        customer_id: str,
        scope: str,
        *,
        status: str = "granted",
        purpose: str = "personalization",
        granted_at: Optional[dt.datetime] = None,
        revoked_at: Optional[dt.datetime] = None,
        consent_id: Optional[str] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("MC-0001: customer_id cannot be empty")
        if scope not in VALID_SCOPES:
            raise ValueError(f"MC-0002: unknown consent scope {scope!r}")
        if status not in VALID_STATUSES:
            raise ValueError(f"MC-0003: invalid status {status!r}")
        self.customer_id = customer_id.strip()
        self.scope = scope
        self.status = status
        self.purpose = purpose
        self.granted_at = granted_at or dt.datetime.now(dt.timezone.utc)
        self.revoked_at = revoked_at
        self.consent_id = consent_id or uuid.uuid4().hex

    def grant(self) -> None:
        self.status = "granted"
        self.revoked_at = None

    def deny(self) -> None:
        self.status = "denied"

    def revoke(self) -> None:
        self.status = "revoked"
        self.revoked_at = dt.datetime.now(dt.timezone.utc)

    def is_granted(self) -> bool:
        return self.status == "granted"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "consent_id": self.consent_id,
            "customer_id": self.customer_id,
            "scope": self.scope,
            "status": self.status,
            "purpose": self.purpose,
            "granted_at": self.granted_at.isoformat(),
            "revoked_at": self.revoked_at.isoformat() if self.revoked_at else None,
        }


class MemoryConsentStore:
    """Registry of consent records keyed by customer_id + scope."""

    def __init__(self) -> None:
        self._consents: Dict[str, MemoryConsent] = {}

    @staticmethod
    def _key(customer_id: str, scope: str) -> str:
        return f"{customer_id}:{scope}"

    def upsert(self, consent: MemoryConsent) -> MemoryConsent:
        if not isinstance(consent, MemoryConsent):
            raise TypeError("MC-0004: expected MemoryConsent")
        self._consents[self._key(consent.customer_id, consent.scope)] = consent
        return consent

    def grant(self, customer_id: str, scope: str, *, purpose: str = "personalization") -> MemoryConsent:
        if not customer_id.strip():
            raise ValueError("MC-0001: customer_id cannot be empty")
        if scope not in VALID_SCOPES:
            raise ValueError(f"MC-0002: unknown consent scope {scope!r}")
        consent = MemoryConsent(customer_id.strip(), scope, purpose=purpose)
        self._consents[self._key(consent.customer_id, scope)] = consent
        return consent

    def get(self, customer_id: str, scope: str) -> Optional[MemoryConsent]:
        return self._consents.get(self._key(customer_id, scope))

    def can_use(self, customer_id: str, scope: str) -> bool:
        consent = self.get(customer_id, scope)
        return consent is not None and consent.is_granted()

    def revoke_all(self, customer_id: str) -> int:
        keys = [k for k in self._consents if k.startswith(f"{customer_id}:")]
        for key in keys:
            self._consents[key].revoke()
        return len(keys)

    def for_customer(self, customer_id: str) -> List[MemoryConsent]:
        return [c for c in self._consents.values() if c.customer_id == customer_id]

    def to_dict(self) -> Dict[str, Any]:
        return {k: v.to_dict() for k, v in self._consents.items()}

    def __len__(self) -> int:
        return len(self._consents)
