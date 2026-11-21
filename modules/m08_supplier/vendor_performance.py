"""M08 Supplier / Procurement — vendor_performance.

Purpose
-------
Tracks supplier delivery performance: on-time rate, quality rate, and an
aggregate score.

Boundary
--------
* Metrics only. No business logic.

Code → tests/modules/m08_supplier/test_vendor_performance.py · 🔒 locked (M08).
"""

from __future__ import annotations

from typing import Any, Dict


class VendorPerformance:
    def __init__(self, supplier_id: str) -> None:
        if not supplier_id.strip():
            raise ValueError("VP-0001: supplier_id cannot be empty")
        self.supplier_id = supplier_id.strip()
        self._deliveries = 0
        self._on_time = 0
        self._quality_ok = 0

    def record_delivery(self, on_time: bool = True, quality_ok: bool = True) -> None:
        self._deliveries += 1
        if on_time:
            self._on_time += 1
        if quality_ok:
            self._quality_ok += 1

    @property
    def deliveries(self) -> int:
        return self._deliveries

    def on_time_rate(self) -> float:
        if self._deliveries == 0:
            return 0.0
        return self._on_time / self._deliveries

    def quality_rate(self) -> float:
        if self._deliveries == 0:
            return 0.0
        return self._quality_ok / self._deliveries

    def score(self) -> float:
        return (self.on_time_rate() + self.quality_rate()) / 2

    def to_dict(self) -> Dict[str, Any]:
        return {
            "supplier_id": self.supplier_id,
            "deliveries": self._deliveries,
            "on_time_rate": round(self.on_time_rate(), 4),
            "quality_rate": round(self.quality_rate(), 4),
            "score": round(self.score(), 4),
        }
