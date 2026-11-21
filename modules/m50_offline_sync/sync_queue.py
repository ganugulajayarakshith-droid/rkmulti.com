"""M50 Offline Sync — sync_queue.

Purpose
-------
FIFO queue of pending local operations (put / delete) awaiting sync.

Boundary
--------
* Queue mechanics only. Application of ops lives in sync_engine.

Code → tests/modules/m50_offline_sync/test_sync_queue.py · 🔒 locked (M50).
"""

from __future__ import annotations

from collections import deque
from typing import Any, Deque, Dict, Optional

_OPERATIONS = {"put", "delete"}


class SyncQueue:
    """Queue of pending offline operations."""

    def __init__(self) -> None:
        self._items: Deque[Dict[str, Any]] = deque()

    def enqueue(self, operation: str, key: str, value: Any = None) -> None:
        if operation not in _OPERATIONS:
            raise ValueError(f"SYQ-0001: invalid operation {operation!r}")
        if not key:
            raise ValueError("SYQ-0002: key cannot be empty")
        self._items.append({"operation": operation, "key": key, "value": value})

    def dequeue(self) -> Optional[Dict[str, Any]]:
        if not self._items:
            return None
        return self._items.popleft()

    def to_dict(self) -> Dict[str, Any]:
        return {"items": [dict(item) for item in self._items]}

    def __len__(self) -> int:
        return len(self._items)
