"""M01 Core Kernel — scheduler.

Purpose
-------
Schedules delayed (one-shot) and periodic jobs in-process. Deterministic
when ``now`` is supplied, so tests can advance time without sleeping.

Boundary
--------
* Scheduling only. No business logic in jobs.
* Not a durable queue; jobs are lost on restart.

Code → tests/core/test_scheduler.py · 🔒 locked (M01).
"""

from __future__ import annotations

import heapq
import threading
import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Callable, List, Optional, Tuple


@dataclass
class ScheduledJob:
    job_id: str
    func: Callable[..., Any]
    interval: float
    next_run: float
    args: Tuple[Any, ...]
    kwargs: dict
    repeat: bool
    cancelled: bool = False


class Scheduler:
    """Min-heap backed job scheduler."""

    def __init__(self) -> None:
        self._heap: List[Tuple[float, int, ScheduledJob]] = []
        self._jobs: dict = {}
        self._counter = 0
        self._lock = threading.RLock()

    def schedule(
        self,
        func: Callable[..., Any],
        *,
        delay: float = 0.0,
        interval: float = 0.0,
        args: Tuple[Any, ...] = (),
        kwargs: Optional[dict] = None,
        now: Optional[float] = None,
    ) -> str:
        if delay < 0:
            raise ValueError("SCH-0001: delay must be >= 0")
        if interval < 0:
            raise ValueError("SCH-0002: interval must be >= 0")
        if not callable(func):
            raise ValueError("SCH-0003: func must be callable")
        current = time.time() if now is None else now
        job_id = uuid.uuid4().hex
        job = ScheduledJob(
            job_id=job_id,
            func=func,
            interval=interval,
            next_run=current + delay,
            args=args,
            kwargs=dict(kwargs or {}),
            repeat=interval > 0,
        )
        with self._lock:
            self._counter += 1
            self._jobs[job_id] = job
            heapq.heappush(self._heap, (job.next_run, self._counter, job))
        return job_id

    def run_due(self, now: Optional[float] = None) -> List[Any]:
        """Run all jobs whose next_run <= now; returns their results."""
        current = time.time() if now is None else now
        results: List[Any] = []
        with self._lock:
            while self._heap and self._heap[0][0] <= current:
                _, _, job = heapq.heappop(self._heap)
                if job.cancelled:
                    continue
                results.append(job.func(*job.args, **job.kwargs))
                if job.repeat:
                    job.next_run += job.interval
                    if job.next_run <= current:
                        # catch up on missed ticks to avoid a burst backlog
                        job.next_run = current + job.interval
                    self._counter += 1
                    heapq.heappush(self._heap, (job.next_run, self._counter, job))
        return results

    def cancel(self, job_id: str) -> bool:
        with self._lock:
            job = self._jobs.pop(job_id, None)
            if job is None:
                return False
            job.cancelled = True
            return True

    def pending(self) -> int:
        with self._lock:
            return sum(1 for _, _, j in self._heap if not j.cancelled)

    def next_run_at(self) -> Optional[float]:
        with self._lock:
            if not self._heap:
                return None
            return self._heap[0][0]

    def __len__(self) -> int:
        return self.pending()
