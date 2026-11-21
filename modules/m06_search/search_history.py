"""M06 Search & Discovery — search_history.

Purpose
-------
Tracks per-user and global search history for recent searches, popular
queries, and history-based autocomplete, bounded to a fixed size.

Boundary
--------
* In-memory store. No persistence.
* Privacy: per-user data is keyed only by an opaque user_id.

Code → tests/modules/m06_search/test_search_history.py · 🔒 locked (M06).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class SearchHistoryEntry:
    query: str
    user_id: Optional[str]
    results_count: int = 0
    timestamp: float = field(default_factory=time.time)
    request_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class SearchHistory:
    """Bounded search-history store (per-user + global)."""

    def __init__(self, max_per_user: int = 100, max_global: int = 10_000) -> None:
        if max_per_user < 0:
            raise ValueError("SH-0001: max_per_user must be >= 0")
        if max_global < 0:
            raise ValueError("SH-0002: max_global must be >= 0")
        self._max_per_user = max_per_user
        self._max_global = max_global
        self._global: List[SearchHistoryEntry] = []
        self._per_user: Dict[str, List[SearchHistoryEntry]] = {}

    def record(
        self,
        query: str,
        user_id: Optional[str] = None,
        results_count: int = 0,
        request_id: Optional[str] = None,
    ) -> SearchHistoryEntry:
        q = query.strip()
        if not q:
            raise ValueError("SH-0003: query cannot be empty")
        if results_count < 0:
            raise ValueError("SH-0004: results_count must be >= 0")
        entry = SearchHistoryEntry(
            query=q,
            user_id=user_id,
            results_count=results_count,
            request_id=request_id or uuid.uuid4().hex,
        )
        self._global.append(entry)
        if len(self._global) > self._max_global:
            self._global = self._global[-self._max_global :]
        if user_id is not None:
            bucket = self._per_user.setdefault(user_id, [])
            bucket.append(entry)
            if len(bucket) > self._max_per_user:
                del bucket[: len(bucket) - self._max_per_user]
        return entry

    def recent(self, user_id: Optional[str] = None, limit: int = 20) -> List[SearchHistoryEntry]:
        if limit < 0:
            raise ValueError("SH-0005: limit must be >= 0")
        source = self._per_user.get(user_id, []) if user_id is not None else self._global
        return list(reversed(source[-limit:]))

    def popular(self, limit: int = 20) -> List[Tuple[str, int]]:
        if limit < 0:
            raise ValueError("SH-0006: limit must be >= 0")
        counts: Dict[str, int] = {}
        for entry in self._global:
            counts[entry.query] = counts.get(entry.query, 0) + 1
        ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        return ranked[:limit]

    def clear(self, user_id: Optional[str] = None) -> int:
        if user_id is None:
            removed = len(self._global)
            self._global = []
            self._per_user = {}
            return removed
        removed = len(self._per_user.get(user_id, []))
        self._per_user.pop(user_id, None)
        self._global = [e for e in self._global if e.user_id != user_id]
        return removed

    def suggest_from_history(self, prefix: str, limit: int = 10) -> List[str]:
        if limit < 0:
            raise ValueError("SH-0007: limit must be >= 0")
        p = prefix.strip().lower()
        if not p:
            return []
        out: List[str] = []
        for query, _ in self.popular(limit * 5):
            if query.lower().startswith(p):
                out.append(query)
            if len(out) >= limit:
                break
        return out

    def __len__(self) -> int:
        return len(self._global)
