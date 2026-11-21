"""M49 Messaging — message_queue.

Purpose
-------
In-memory FIFO queue for outbound messages.

Boundary
--------
* Queue mechanics only. Dispatch lives in message_gateway.

Code → tests/modules/m49_messaging/test_message_queue.py · 🔒 locked (M49).
"""

from __future__ import annotations

from collections import deque
from typing import Any, Deque, Dict, Optional


class MessageQueue:
    """FIFO queue of outbound messages."""

    def __init__(self) -> None:
        self._items: Deque[Dict[str, Any]] = deque()

    def enqueue(self, message: Dict[str, Any]) -> None:
        if not isinstance(message, dict):
            raise TypeError("MSQ-0001: expected dict")
        self._items.append(dict(message))

    def dequeue(self) -> Optional[Dict[str, Any]]:
        if not self._items:
            return None
        return self._items.popleft()

    def peek(self) -> Optional[Dict[str, Any]]:
        if not self._items:
            return None
        return dict(self._items[0])

    def to_dict(self) -> Dict[str, Any]:
        return {"items": [dict(item) for item in self._items]}

    def __len__(self) -> int:
        return len(self._items)
