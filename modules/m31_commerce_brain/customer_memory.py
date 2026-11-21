"""M31 Personal Commerce Brain — customer_memory.

Purpose
-------
Per-customer memory: declared facts and learned observations about a
customer (household size, family members, dietary notes, delivery slot,
etc.). This is the long-term "brain" the AI reads to personalize.

Boundary
--------
* Memory content only. No pricing, stock, or prediction logic.
* Gated by memory_consent when a consent store is supplied.

Code → tests/modules/m31_commerce_brain/test_customer_memory.py · 🔒 locked (M31).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, List, Optional

from modules.m31_commerce_brain.memory_consent import MemoryConsentStore


class CustomerMemory:
    """Facts and observations remembered for one customer."""

    def __init__(
        self,
        customer_id: str,
        *,
        consent_store: Optional[MemoryConsentStore] = None,
        require_consent: bool = False,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("CM-0001: customer_id cannot be empty")
        self.customer_id = customer_id.strip()
        self._facts: Dict[str, Any] = {}
        self._observations: List[Dict[str, Any]] = []
        self._consent_store = consent_store
        self._require_consent = require_consent
        self.updated_at: Optional[dt.datetime] = None

    def _check(self, scope: str) -> None:
        if self._require_consent:
            if self._consent_store is None:
                raise PermissionError("CM-0002: consent store not configured")
            if not self._consent_store.can_use(self.customer_id, scope):
                raise PermissionError(f"CM-0003: consent not granted for scope {scope!r}")

    def set_fact(self, key: str, value: Any, *, scope: str = "preferences") -> None:
        if not key.strip():
            raise ValueError("CM-0004: fact key cannot be empty")
        self._check(scope)
        self._facts[key.strip()] = value
        self.updated_at = dt.datetime.now(dt.timezone.utc)

    def get_fact(self, key: str, default: Any = None, *, scope: str = "preferences") -> Any:
        self._check(scope)
        return self._facts.get(key, default)

    def remove_fact(self, key: str) -> Optional[Any]:
        value = self._facts.pop(key, None)
        if value is not None:
            self.updated_at = dt.datetime.now(dt.timezone.utc)
        return value

    def facts(self, *, scope: str = "preferences") -> Dict[str, Any]:
        self._check(scope)
        return dict(self._facts)

    def record_observation(self, kind: str, value: Any, *, scope: str = "purchase_history") -> None:
        if not kind.strip():
            raise ValueError("CM-0005: observation kind cannot be empty")
        self._check(scope)
        self._observations.append(
            {
                "kind": kind.strip(),
                "value": value,
                "scope": scope,
                "recorded_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            }
        )

    def observations(self, kind: Optional[str] = None) -> List[Dict[str, Any]]:
        if kind is None:
            return list(self._observations)
        return [o for o in self._observations if o["kind"] == kind]

    def merge(self, other: "CustomerMemory") -> None:
        if other.customer_id != self.customer_id:
            raise ValueError("CM-0006: cannot merge memories for different customers")
        self._facts.update(other._facts)
        self._observations.extend(other._observations)
        self.updated_at = dt.datetime.now(dt.timezone.utc)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "facts": dict(self._facts),
            "observations": list(self._observations),
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def __len__(self) -> int:
        return len(self._facts)
