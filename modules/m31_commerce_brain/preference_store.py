"""M31 Personal Commerce Brain — preference_store.

Purpose
-------
Customer preferences (language, brand, unit, delivery slot, substitution,
dietary, notification channel) keyed by customer. These preferences shape
every suggestion and message the AI produces.

Boundary
--------
* Preference data only. No prediction or pricing logic.
* Gated by memory_consent when a consent store is supplied.

Code → tests/modules/m31_commerce_brain/test_preference_store.py · 🔒 locked (M31).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m31_commerce_brain.memory_consent import MemoryConsentStore


class PreferenceStore:
    """Per-customer key/value preference store."""

    def __init__(
        self,
        consent_store: Optional[MemoryConsentStore] = None,
        require_consent: bool = False,
    ) -> None:
        self._preferences: Dict[str, Dict[str, Any]] = {}
        self._consent_store = consent_store
        self._require_consent = require_consent

    def _check(self, customer_id: str) -> None:
        if self._require_consent:
            if self._consent_store is None:
                raise PermissionError("PS-0001: consent store not configured")
            if not self._consent_store.can_use(customer_id, "preferences"):
                raise PermissionError("PS-0002: preferences consent not granted")

    def set(self, customer_id: str, key: str, value: Any) -> None:
        if not customer_id.strip():
            raise ValueError("PS-0003: customer_id cannot be empty")
        if not key.strip():
            raise ValueError("PS-0004: preference key cannot be empty")
        self._check(customer_id.strip())
        self._preferences.setdefault(customer_id.strip(), {})[key.strip()] = value

    def get(self, customer_id: str, key: str, default: Any = None) -> Any:
        self._check(customer_id)
        return self._preferences.get(customer_id, {}).get(key, default)

    def all(self, customer_id: str) -> Dict[str, Any]:
        self._check(customer_id)
        return dict(self._preferences.get(customer_id, {}))

    def remove(self, customer_id: str, key: str) -> Optional[Any]:
        return self._preferences.get(customer_id, {}).pop(key, None)

    def has(self, customer_id: str, key: str) -> bool:
        return key in self._preferences.get(customer_id, {})

    def customers(self) -> List[str]:
        return list(self._preferences.keys())

    def to_dict(self) -> Dict[str, Dict[str, Any]]:
        return {cid: dict(prefs) for cid, prefs in self._preferences.items()}

    def __len__(self) -> int:
        return len(self._preferences)
