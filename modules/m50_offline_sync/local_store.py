"""M50 Offline Sync — local_store.

Purpose
-------
Offline-tolerant local key-value store with per-key revision and timestamp.

Boundary
--------
* Local persistence + versioning only. Conflict logic lives in conflict_resolver.

Code → tests/modules/m50_offline_sync/test_local_store.py · 🔒 locked (M50).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional


class LocalStore:
    """Versioned local key-value store."""

    def __init__(self) -> None:
        self._data: Dict[str, Dict[str, Any]] = {}
        self._revision = 0

    def put(self, key: str, value: Any, *, updated_at: Optional[dt.datetime] = None) -> Dict[str, Any]:
        if not key:
            raise ValueError("LST-0001: key cannot be empty")
        self._revision += 1
        entry: Dict[str, Any] = {
            "value": value,
            "updated_at": (updated_at or dt.datetime.now(dt.timezone.utc)).isoformat(),
            "revision": self._revision,
        }
        self._data[key] = entry
        return dict(entry)

    def get(self, key: str) -> Optional[Dict[str, Any]]:
        entry = self._data.get(key)
        return dict(entry) if entry is not None else None

    def value(self, key: str) -> Any:
        entry = self.get(key)
        return entry["value"] if entry is not None else None

    def delete(self, key: str) -> None:
        if key not in self._data:
            raise KeyError(f"LST-0002: unknown key {key!r}")
        del self._data[key]

    def all(self) -> Dict[str, Dict[str, Any]]:
        return {key: dict(entry) for key, entry in self._data.items()}

    def __len__(self) -> int:
        return len(self._data)
