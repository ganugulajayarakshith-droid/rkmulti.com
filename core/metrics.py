"""M01 Core Kernel — metrics.

Purpose
-------
In-memory metrics registry: counters, gauges, timers and histograms for
operational visibility.

Boundary
--------
* Observation only. No business logic.

Code → tests/core/test_metrics.py · 🔒 locked (M01).
"""

from __future__ import annotations

import threading
from typing import Any, Dict, List, Optional


class Metrics:
    def __init__(self) -> None:
        self._counters: Dict[str, int] = {}
        self._gauges: Dict[str, float] = {}
        self._histograms: Dict[str, List[float]] = {}
        self._lock = threading.RLock()

    @staticmethod
    def _key(name: str, tags: Optional[dict] = None) -> str:
        tag_part = repr(sorted((tags or {}).items())) if tags else ""
        return f"{name}{tag_part}"

    def increment(self, name: str, value: int = 1, tags: Optional[dict] = None) -> None:
        with self._lock:
            key = self._key(name, tags)
            self._counters[key] = self._counters.get(key, 0) + value

    def decrement(self, name: str, value: int = 1, tags: Optional[dict] = None) -> None:
        self.increment(name, -value, tags)

    def gauge(self, name: str, value: float, tags: Optional[dict] = None) -> None:
        with self._lock:
            self._gauges[self._key(name, tags)] = value

    def timing(self, name: str, seconds: float, tags: Optional[dict] = None) -> None:
        self.observe(name, seconds, tags)

    def observe(self, name: str, value: float, tags: Optional[dict] = None) -> None:
        with self._lock:
            key = self._key(name, tags)
            self._histograms.setdefault(key, []).append(value)

    def get_counter(self, name: str, tags: Optional[dict] = None) -> int:
        with self._lock:
            return self._counters.get(self._key(name, tags), 0)

    def get_gauge(self, name: str, tags: Optional[dict] = None) -> Optional[float]:
        with self._lock:
            return self._gauges.get(self._key(name, tags))

    def histogram_percentile(self, name: str, percentile: float, tags: Optional[dict] = None) -> Optional[float]:
        with self._lock:
            values = self._histograms.get(self._key(name, tags))
            if not values:
                return None
            ordered = sorted(values)
            index = max(0, int(len(ordered) * percentile))
            if index >= len(ordered):
                index = len(ordered) - 1
            return ordered[index]

    def snapshot(self) -> Dict[str, Any]:
        with self._lock:
            return {
                "counters": dict(self._counters),
                "gauges": dict(self._gauges),
                "histograms": {k: list(v) for k, v in self._histograms.items()},
            }
