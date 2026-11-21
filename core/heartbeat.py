"""M01 Core Kernel — heartbeat.

Purpose
-------
Tracks the last-beat timestamp per component so stale/dead components can
be detected.

Boundary
--------
* Timing bookkeeping only. No business logic.

Code → tests/core/test_heartbeat.py · 🔒 locked (M01).
"""

from __future__ import annotations

import time
from typing import Dict, List, Optional


class Heartbeat:
    def __init__(self) -> None:
        self._beats: Dict[str, float] = {}

    def beat(self, name: str, now: Optional[float] = None) -> float:
        if not name.strip():
            raise ValueError("HB-0001: component name cannot be empty")
        current = time.time() if now is None else now
        self._beats[name] = current
        return current

    def last_beat(self, name: str) -> Optional[float]:
        return self._beats.get(name)

    def is_alive(self, name: str, timeout: float, now: Optional[float] = None) -> bool:
        if timeout < 0:
            raise ValueError("HB-0002: timeout must be >= 0")
        last = self._beats.get(name)
        if last is None:
            return False
        current = time.time() if now is None else now
        return (current - last) <= timeout

    def stale(self, timeout: float, now: Optional[float] = None) -> List[str]:
        if timeout < 0:
            raise ValueError("HB-0003: timeout must be >= 0")
        current = time.time() if now is None else now
        return sorted(
            name
            for name, last in self._beats.items()
            if (current - last) > timeout
        )

    def remove(self, name: str) -> bool:
        return self._beats.pop(name, None) is not None

    def all_beats(self) -> Dict[str, float]:
        return dict(self._beats)

    def __len__(self) -> int:
        return len(self._beats)
