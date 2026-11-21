"""M01 Core Kernel — health_monitor.

Purpose
-------
Aggregates health checks from components and reports an overall status.

Boundary
--------
* Reporting only. No business logic.

Code → tests/core/test_health_monitor.py · 🔒 locked (M01).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Tuple

CheckFn = Callable[[], Tuple[bool, str]]


@dataclass
class HealthStatus:
    status: str  # "ok" | "degraded" | "unhealthy"
    checks: Dict[str, Tuple[bool, str]] = field(default_factory=dict)

    @property
    def is_healthy(self) -> bool:
        return self.status == "ok"


class HealthMonitor:
    def __init__(self) -> None:
        self._checks: Dict[str, CheckFn] = {}

    def register(self, name: str, check_fn: CheckFn) -> None:
        if not name.strip():
            raise ValueError("HLT-0001: check name cannot be empty")
        if not callable(check_fn):
            raise ValueError("HLT-0002: check_fn must be callable")
        self._checks[name] = check_fn

    def unregister(self, name: str) -> bool:
        return self._checks.pop(name, None) is not None

    def check(self, name: str) -> Optional[Tuple[bool, str]]:
        check_fn = self._checks.get(name)
        if check_fn is None:
            return None
        return check_fn()

    def check_all(self) -> HealthStatus:
        results: Dict[str, Tuple[bool, str]] = {}
        for name, check_fn in self._checks.items():
            try:
                results[name] = check_fn()
            except Exception as exc:  # noqa: BLE001
                results[name] = (False, f"{type(exc).__name__}: {exc}")
        if not results:
            status = "ok"
        elif all(ok for ok, _ in results.values()):
            status = "ok"
        elif any(ok for ok, _ in results.values()):
            status = "degraded"
        else:
            status = "unhealthy"
        return HealthStatus(status=status, checks=results)

    def is_healthy(self) -> bool:
        return self.check_all().is_healthy

    def checks(self) -> List[str]:
        return list(self._checks)
