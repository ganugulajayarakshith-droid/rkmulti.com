"""M55 AI Governance — ai_monitoring.

Purpose
-------
Monitors AI model latency and error rate against health thresholds.

Boundary
--------
* Monitoring math only. No alerting (see M48).

Code → tests/modules/m55_ai_governance/test_ai_monitoring.py · 🔒 locked (M55).
"""

from __future__ import annotations

from typing import Any, Dict, List


class AiMonitoring:
    """Monitors AI model health."""

    def __init__(self, latency_threshold_ms: float = 2000.0, error_rate_threshold: float = 0.1) -> None:
        if latency_threshold_ms <= 0:
            raise ValueError("AMO-0001: latency_threshold_ms must be positive")
        if error_rate_threshold < 0 or error_rate_threshold > 1:
            raise ValueError("AMO-0002: error_rate_threshold must be between 0 and 1")
        self.latency_threshold_ms = latency_threshold_ms
        self.error_rate_threshold = error_rate_threshold
        self._latencies: List[float] = []
        self._errors = 0

    def record(self, latency_ms: float, error: bool = False) -> None:
        if latency_ms < 0:
            raise ValueError("AMO-0003: latency_ms cannot be negative")
        if not isinstance(error, bool):
            raise TypeError("AMO-0004: error must be a bool")
        self._latencies.append(latency_ms)
        if error:
            self._errors += 1

    def average_latency_ms(self) -> float:
        if not self._latencies:
            return 0.0
        return sum(self._latencies) / len(self._latencies)

    def error_rate(self) -> float:
        if not self._latencies:
            return 0.0
        return self._errors / len(self._latencies)

    def is_healthy(self) -> bool:
        return self.average_latency_ms() <= self.latency_threshold_ms and self.error_rate() <= self.error_rate_threshold

    def to_dict(self) -> Dict[str, Any]:
        return {
            "count": len(self._latencies),
            "average_latency_ms": self.average_latency_ms(),
            "error_rate": self.error_rate(),
            "healthy": self.is_healthy(),
        }

    def __len__(self) -> int:
        return len(self._latencies)
