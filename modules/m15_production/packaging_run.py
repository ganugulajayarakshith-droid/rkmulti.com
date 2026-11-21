"""M15 Production & Processing — packaging_run.

Purpose
-------
A packaging run: packages produced from a batch.

Boundary
--------
* Packaging data. Quantity uses Decimal.

Code → tests/modules/m15_production/test_packaging_run.py · 🔒 locked (M15).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class PackagingRun:
    def __init__(self, run_id: str, batch_id: str, *, packages_produced: object, unit: str = "pack") -> None:
        if not run_id.strip():
            raise ValueError("PKR-0001: run_id cannot be empty")
        if not batch_id.strip():
            raise ValueError("PKR-0002: batch_id cannot be empty")
        value = Decimal(str(packages_produced))
        if value < 0:
            raise ValueError("PKR-0003: packages_produced must be >= 0")
        self.run_id = run_id.strip()
        self.batch_id = batch_id.strip()
        self.packages_produced = value
        self.unit = unit

    def to_dict(self) -> Dict[str, Any]:
        return {
            "run_id": self.run_id,
            "batch_id": self.batch_id,
            "packages_produced": str(self.packages_produced),
            "unit": self.unit,
        }
