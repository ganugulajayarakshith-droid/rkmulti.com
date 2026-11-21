"""M06 Search & Discovery — search_cache.

Purpose
-------
Caches serialised search responses keyed by the normalised query +
filters, with TTL expiry and LRU eviction to bound memory usage.

Boundary
--------
* Transparent, best-effort cache; callers must not rely on a hit.
* Thread-safe.

Code → tests/modules/m06_search/test_search_cache.py · 🔒 locked (M06).
"""

from __future__ import annotations

import threading
import time
from collections import OrderedDict
from dataclasses import dataclass
from typing import Any, Dict, Optional


@dataclass
class CacheEntry:
    key: str
    value: Any
    expires_at: Optional[float]
    created_at: float


class SearchCache:
    """Thread-safe TTL + LRU cache for search responses."""

    def __init__(self, max_size: int = 256, default_ttl: float = 300.0) -> None:
        if max_size < 0:
            raise ValueError("SC-0001: max_size must be >= 0")
        if default_ttl < 0:
            raise ValueError("SC-0002: default_ttl must be >= 0")
        self._max_size = max_size
        self._default_ttl = default_ttl
        self._store: OrderedDict[str, CacheEntry] = OrderedDict()
        self._lock = threading.RLock()
        self._hits = 0
        self._misses = 0
        self._evictions = 0

    @staticmethod
    def normalize_key(query: str, filters: Optional[Dict[str, Any]] = None) -> str:
        q = " ".join(query.strip().lower().split())
        f = repr(sorted((filters or {}).items()))
        return f"{q}||{f}"

    def get(self, key: str) -> Optional[Any]:
        with self._lock:
            self._evict_expired()
            entry = self._store.get(key)
            if entry is None:
                self._misses += 1
                return None
            self._hits += 1
            self._store.move_to_end(key)
            return entry.value

    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> None:
        with self._lock:
            ttl_value = self._default_ttl if ttl is None else ttl
            if ttl_value < 0:
                raise ValueError("SC-0003: ttl must be >= 0")
            expires_at = time.time() + ttl_value if ttl_value > 0 else None
            self._store[key] = CacheEntry(key, value, expires_at, time.time())
            self._store.move_to_end(key)
            self._evict_lru()

    def delete(self, key: str) -> bool:
        with self._lock:
            if key in self._store:
                del self._store[key]
                return True
            return False

    def has(self, key: str) -> bool:
        with self._lock:
            self._evict_expired()
            return key in self._store

    def clear(self) -> None:
        with self._lock:
            self._store.clear()

    def stats(self) -> Dict[str, int]:
        with self._lock:
            self._evict_expired()
            return {
                "size": len(self._store),
                "hits": self._hits,
                "misses": self._misses,
                "evictions": self._evictions,
            }

    def __len__(self) -> int:
        with self._lock:
            self._evict_expired()
            return len(self._store)

    # -- internals -------------------------------------------------------
    def _evict_expired(self) -> None:
        now = time.time()
        expired = [
            k
            for k, e in self._store.items()
            if e.expires_at is not None and e.expires_at <= now
        ]
        for k in expired:
            del self._store[k]

    def _evict_lru(self) -> None:
        while self._max_size > 0 and len(self._store) > self._max_size:
            self._store.popitem(last=False)
            self._evictions += 1
