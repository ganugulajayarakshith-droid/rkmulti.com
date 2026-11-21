"""M50 Offline Sync — sync_engine.

Purpose
-------
Orchestrates offline sync: pushes local entries to a remote dict and pulls
remote entries into local storage with conflict resolution.

Boundary
--------
* Push/pull orchestration only. Policy lives in conflict_resolver.

Code → tests/modules/m50_offline_sync/test_sync_engine.py · 🔒 locked (M50).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional

from modules.m50_offline_sync.conflict_resolver import ConflictResolver
from modules.m50_offline_sync.local_store import LocalStore


class SyncEngine:
    """Orchestrates push/pull sync."""

    def __init__(self, local: LocalStore, resolver: Optional[ConflictResolver] = None) -> None:
        if not isinstance(local, LocalStore):
            raise TypeError("SYE-0001: expected LocalStore")
        self.local = local
        self.resolver = resolver or ConflictResolver()

    def push(self, remote: Dict[str, Dict[str, Any]]) -> int:
        for key, entry in self.local.all().items():
            remote[key] = dict(entry)
        return len(self.local)

    def pull(self, remote: Dict[str, Dict[str, Any]]) -> int:
        count = 0
        for key, entry in remote.items():
            local_entry = self.local.get(key)
            if local_entry is None:
                self.local.put(key, entry["value"], updated_at=self._parse(entry["updated_at"]))
            else:
                winner = self.resolver.resolve(key, local_entry, entry)
                self.local.put(key, winner["value"], updated_at=self._parse(winner["updated_at"]))
            count += 1
        return count

    @staticmethod
    def _parse(iso: str) -> dt.datetime:
        return dt.datetime.fromisoformat(iso)

    def to_dict(self) -> Dict[str, Any]:
        return {"local": self.local.all()}

    def __len__(self) -> int:
        return len(self.local)
