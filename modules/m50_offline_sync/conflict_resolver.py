"""M50 Offline Sync — conflict_resolver.

Purpose
-------
Resolves a conflict between local and remote versions of a key using
last-write-wins (by updated_at).

Boundary
--------
* Conflict policy only. No I/O.

Code → tests/modules/m50_offline_sync/test_conflict_resolver.py · 🔒 locked (M50).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict


class ConflictResolver:
    """Last-write-wins conflict resolution."""

    def resolve(self, key: str, local: Dict[str, Any], remote: Dict[str, Any]) -> Dict[str, Any]:
        local_ts = dt.datetime.fromisoformat(local["updated_at"])
        remote_ts = dt.datetime.fromisoformat(remote["updated_at"])
        if local_ts >= remote_ts:
            return dict(local)
        return dict(remote)
