"""M01 Core Kernel — recovery_manager.

Purpose
-------
Retry with exponential backoff and a circuit breaker that opens after a
failure threshold and allows a half-open probe after a recovery timeout.

Boundary
--------
* Failure handling only. No business logic.

Code → tests/core/test_recovery_manager.py · 🔒 locked (M01).
"""

from __future__ import annotations

import time
from typing import Any, Callable, Dict, Optional, Tuple, Type


class RecoveryManager:
    """Retries callables with exponential backoff."""

    def __init__(self, base_delay: float = 0.05, max_delay: float = 1.0) -> None:
        if base_delay < 0 or max_delay < 0:
            raise ValueError("RCM-0001: delays must be >= 0")
        self.base_delay = base_delay
        self.max_delay = max_delay
        self._failures: Dict[str, int] = {}

    def execute(
        self,
        fn: Callable[..., Any],
        *args: Any,
        retries: int = 3,
        backoff: Optional[float] = None,
        max_backoff: Optional[float] = None,
        exceptions: Tuple[Type[Exception], ...] = (Exception,),
        key: str = "default",
        **kwargs: Any,
    ) -> Any:
        if retries < 0:
            raise ValueError("RCM-0002: retries must be >= 0")
        delay = self.base_delay if backoff is None else backoff
        max_delay = self.max_delay if max_backoff is None else max_backoff
        if delay < 0 or max_delay < 0:
            raise ValueError("RCM-0001: delays must be >= 0")
        last: Optional[Exception] = None
        for attempt in range(retries + 1):
            try:
                return fn(*args, **kwargs)
            except exceptions as exc:  # noqa: BLE001
                last = exc
                self._failures[key] = self._failures.get(key, 0) + 1
                if attempt < retries:
                    time.sleep(delay)
                    delay = min(delay * 2, max_delay)
        assert last is not None
        raise last

    def failures(self, key: str = "default") -> int:
        return self._failures.get(key, 0)

    def reset(self, key: str = "default") -> None:
        self._failures.pop(key, None)


class CircuitBreaker:
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"

    def __init__(self, failure_threshold: int = 3, recovery_timeout: float = 1.0) -> None:
        if failure_threshold < 1:
            raise ValueError("RCM-0003: failure_threshold must be >= 1")
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self._state = self.CLOSED
        self._failures = 0
        self._opened_at: Optional[float] = None

    @property
    def state(self) -> str:
        if self._state == self.OPEN and self._opened_at is not None:
            if time.time() - self._opened_at >= self.recovery_timeout:
                self._state = self.HALF_OPEN
        return self._state

    def record_success(self) -> None:
        self._failures = 0
        self._state = self.CLOSED
        self._opened_at = None

    def record_failure(self) -> None:
        self._failures += 1
        if self._state == self.HALF_OPEN or self._failures >= self.failure_threshold:
            self._state = self.OPEN
            self._opened_at = time.time()

    def allow(self) -> bool:
        return self.state != self.OPEN

    def call(self, fn: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
        if not self.allow():
            raise RuntimeError("RCM-0004: circuit is open")
        try:
            result = fn(*args, **kwargs)
        except Exception:  # noqa: BLE001
            self.record_failure()
            raise
        self.record_success()
        return result
