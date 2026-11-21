"""M01 Core Kernel — shutdown.

Purpose
-------
Graceful shutdown: register cleanup callbacks and run them in LIFO order
exactly once.

Boundary
--------
* Lifecycle plumbing only. No business logic.

Code → tests/core/test_shutdown.py · 🔒 locked (M01).
"""

from __future__ import annotations

from typing import Callable, List, Optional


class ShutdownManager:
    def __init__(self) -> None:
        self._callbacks: List[tuple] = []
        self._state = "running"  # running -> shutting_down -> shutdown

    def register(self, callback: Callable[[], None], *, name: Optional[str] = None) -> None:
        if not callable(callback):
            raise ValueError("SDN-0001: callback must be callable")
        if self._state != "running":
            raise RuntimeError("SDN-0002: cannot register after shutdown began")
        self._callbacks.append((name or callback.__name__, callback))

    def shutdown(self) -> List[str]:
        """Run callbacks in reverse registration order; idempotent."""
        if self._state == "shutdown":
            return []
        self._state = "shutting_down"
        completed: List[str] = []
        for name, callback in reversed(self._callbacks):
            callback()
            completed.append(name)
        self._callbacks.clear()
        self._state = "shutdown"
        return completed

    def is_shutdown(self) -> bool:
        return self._state == "shutdown"

    @property
    def state(self) -> str:
        return self._state

    def __len__(self) -> int:
        return len(self._callbacks)
