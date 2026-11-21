"""M01 Core Kernel — exception_handler.

Purpose
-------
Central exception handling: maps exception types to stable error codes,
safely wraps calls, and provides retry with exponential backoff.

Boundary
--------
* Error plumbing only. No business logic.

Code → tests/core/test_exception_handler.py · 🔒 locked (M01).
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Optional, Tuple, Type


@dataclass
class HandledResult:
    ok: bool
    value: Any = None
    error_code: Optional[str] = None
    exception: Optional[Exception] = None


class ExceptionHandler:
    def __init__(self, error_map: Optional[Dict[Type[Exception], str]] = None) -> None:
        self._error_map: Dict[Type[Exception], str] = dict(error_map or {})

    def map(self, exc_type: Type[Exception], code: str) -> "ExceptionHandler":
        self._error_map[exc_type] = code
        return self

    def code_for(self, exc: Exception) -> str:
        for exc_type, code in self._error_map.items():
            if isinstance(exc, exc_type):
                return code
        return f"{type(exc).__name__.upper()}-0001"

    def safe_call(self, fn: Callable[..., Any], *args: Any, **kwargs: Any) -> HandledResult:
        try:
            return HandledResult(ok=True, value=fn(*args, **kwargs))
        except Exception as exc:  # noqa: BLE001
            return HandledResult(
                ok=False,
                error_code=self.code_for(exc),
                exception=exc,
            )

    def retry(
        self,
        fn: Callable[..., Any],
        *args: Any,
        retries: int = 3,
        backoff: float = 0.05,
        max_backoff: float = 1.0,
        exceptions: Tuple[Type[Exception], ...] = (Exception,),
        on_retry: Optional[Callable[[Exception, int], None]] = None,
        **kwargs: Any,
    ) -> HandledResult:
        if retries < 0:
            raise ValueError("EXH-0001: retries must be >= 0")
        delay = backoff
        last: Optional[Exception] = None
        for attempt in range(retries + 1):
            try:
                return HandledResult(ok=True, value=fn(*args, **kwargs))
            except exceptions as exc:  # noqa: BLE001
                last = exc
                if attempt < retries:
                    if on_retry:
                        on_retry(exc, attempt + 1)
                    time.sleep(delay)
                    delay = min(delay * 2, max_backoff)
        return HandledResult(
            ok=False,
            error_code=self.code_for(last) if last else None,
            exception=last,
        )
