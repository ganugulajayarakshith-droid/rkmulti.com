"""M01 Core Kernel — cache.

Purpose
-------
General-purpose thread-safe cache with TTL expiry, LRU eviction, and a
compute-once ``get_or_set`` helper.

Boundary
--------
* Infra cache. No business logic. (Module-specific caches, e.g. M06
  search_cache, build on the same patterns.)

Code → tests/core/test_cache.py · 🔒 locked (M01).
"""

from __future__ import annotations

import threading
import time
from collections import OrderedDict
from typing import Any, Callable, Dict, Optional


class Cache:
    def __init__(self, max_size: int = 1024, default_ttl: float = 300.0) -> None:
        if max_size < 0:
            raise ValueError("CH-0001: max_size must be >= 0")
        if default_ttl < 0:
            raise ValueError("CH-0002: default_ttl must be >= 0")
        self._max_size = max_size
        self._default_ttl = default_ttl
        self._store: OrderedDict[str, tuple] = OrderedDict()
        self._lock = threading.RLock()
        self._hits = 0
        self._misses = 0
        self._evictions = 0

    def get(self, key: str) -> Optional[Any]:
        with self._lock:
            self._evict_expired()
            entry = self._store.get(key)
            if entry is None:
                self._misses += 1
                return None
            self._hits += 1
            self._store.move_to_end(key)
            return entry[0]

    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> None:
        with self._lock:
            ttl_value = self._default_ttl if ttl is None else ttl
            if ttl_value < 0:
                raise ValueError("CH-0003: ttl must be >= 0")
            expires = time.time() + ttl_value if ttl_value > 0 else None
            self._store[key] = (value, expires)
            self._store.move_to_end(key)
            self._evict_lru()

    def get_or_set(self, key: str, factory: Callable[[], Any], ttl: Optional[float] = None) -> Any:
        with self._lock:
            self._evict_expired()
            if key in self._store:
                self._hits += 1
                self._store.move_to_end(key)
                return self._store[key][0]
            self._misses += 1
            value = factory()
            self.set(key, value, ttl=ttl)
            return value

    def delete(self, key: str) -> bool:
        with self._lock:
            if key in self._store:
                del self._store[key]
                return True
            return False

    def clear(self) -> None:
        with self._lock:
            self._store.clear()

    def has(self, key: str) -> bool:
        with self._lock:
            self._evict_expired()
            return key in self._store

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

    def _evict_expired(self) -> None:
        now = time.time()
        expired = [k for k, (_, exp) in self._store.items() if exp is not None and exp <= now]
        for k in expired:
            del self._store[k]

    def _evict_lru(self) -> None:
        while self._max_size > 0 and len(self._store) > self._max_size:
            self._store.popitem(last=False)
            self._evictions += 1
