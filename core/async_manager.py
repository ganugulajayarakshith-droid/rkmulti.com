"""M01 Core Kernel — async_manager.

Purpose
-------
Manages background/parallel execution using a thread pool and provides a
small asyncio bridge, so blocking and async work can coexist.

Boundary
--------
* Execution only. No business logic.
* Callers own task cleanup (shutdown is explicit).

Code → tests/core/test_async_manager.py · 🔒 locked (M01).
"""

from __future__ import annotations

import asyncio
import concurrent.futures
from typing import Any, Callable, Iterable, List, Optional


class AsyncManager:
    """Thin wrapper over ThreadPoolExecutor with an asyncio helper."""

    def __init__(self, max_workers: int = 4) -> None:
        if max_workers < 1:
            raise ValueError("ASM-0001: max_workers must be >= 1")
        self._executor = concurrent.futures.ThreadPoolExecutor(
            max_workers=max_workers
        )

    def submit(self, fn: Callable[..., Any], *args: Any, **kwargs: Any) -> concurrent.futures.Future:
        return self._executor.submit(fn, *args, **kwargs)

    # Alias used across the codebase.
    run_in_background = submit

    def map(self, fn: Callable[..., Any], iterable: Iterable[Any]) -> List[Any]:
        return list(self._executor.map(fn, iterable))

    def wait(self, futures: Iterable[concurrent.futures.Future], timeout: Optional[float] = None) -> None:
        done, _ = concurrent.futures.wait(list(futures), timeout=timeout)
        if timeout is not None:
            remaining = [f for f in futures if f not in done]
            if remaining:
                raise TimeoutError("ASM-0002: timed out waiting for futures")

    def shutdown(self, wait: bool = True) -> None:
        self._executor.shutdown(wait=wait)

    @staticmethod
    def run_coroutine(coro: Any) -> Any:
        """Run an asyncio coroutine to completion on a fresh loop."""
        return asyncio.run(coro)
