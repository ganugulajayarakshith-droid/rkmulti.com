"""M04 Customer Management — customer_profile.

Purpose
-------
Extended customer profile: family size, notes, tags, and a reference to
communication preferences.

Boundary
--------
* Reference data only.

Code → tests/modules/m04_customer/test_customer_profile.py · 🔒 locked (M04).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional


class CustomerProfile:
    def __init__(
        self,
        customer_id: str,
        *,
        family_size: Optional[int] = None,
        notes: str = "",
        tags: Optional[List[str]] = None,
        preferences: Optional[Dict[str, Any]] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("CP-0001: customer_id cannot be empty")
        if family_size is not None and family_size < 1:
            raise ValueError("CP-0002: family_size must be >= 1")
        self.customer_id = customer_id.strip()
        self.family_size = family_size
        self.notes = notes
        self.tags: List[str] = []
        for tag in tags or []:
            self.add_tag(tag)
        self.preferences = dict(preferences or {})

    def add_tag(self, tag: str) -> None:
        tag = tag.strip().lower()
        if tag and tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag: str) -> bool:
        tag = tag.strip().lower()
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False

    def has_tag(self, tag: str) -> bool:
        return tag.strip().lower() in self.tags

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "family_size": self.family_size,
            "notes": self.notes,
            "tags": list(self.tags),
            "preferences": dict(self.preferences),
        }
