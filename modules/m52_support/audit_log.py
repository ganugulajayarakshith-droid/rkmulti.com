"""M52 Support — audit_log.

Purpose
-------
Append-only audit trail of actor/action/entity events.

Boundary
--------
* Audit recording + query only. No business logic.

Code → tests/modules/m52_support/test_audit_log.py · 🔒 locked (M52).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, List, Optional


class AuditLog:
    """Append-only audit trail."""

    def __init__(self) -> None:
        self._entries: List[Dict[str, Any]] = []

    def record(self, actor: str, action: str, entity: str, *, details: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if not actor.strip():
            raise ValueError("AUD-0001: actor cannot be empty")
        if not action.strip():
            raise ValueError("AUD-0002: action cannot be empty")
        if not entity.strip():
            raise ValueError("AUD-0003: entity cannot be empty")
        entry: Dict[str, Any] = {
            "entry_id": uuid.uuid4().hex,
            "actor": actor.strip(),
            "action": action.strip(),
            "entity": entity.strip(),
            "details": details or {},
            "at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }
        self._entries.append(entry)
        return dict(entry)

    def entries(self) -> List[Dict[str, Any]]:
        return [dict(entry) for entry in self._entries]

    def for_entity(self, entity: str) -> List[Dict[str, Any]]:
        return [dict(entry) for entry in self._entries if entry["entity"] == entity]

    def to_dict(self) -> Dict[str, Any]:
        return {"entries": self.entries()}

    def __len__(self) -> int:
        return len(self._entries)
