"""M21 Delivery Intelligence — driver_allocator.

Purpose
-------
Allocates deliveries to drivers (least-loaded first).

Boundary
--------
* Allocation logic.

Code → tests/modules/m21_delivery_intelligence/test_driver_allocator.py · 🔒 locked (M21).
"""

from __future__ import annotations

from typing import Dict, List, Optional


class DriverAllocator:
    def __init__(self, driver_ids: List[str]) -> None:
        if not driver_ids:
            raise ValueError("DA-0001: at least one driver required")
        self._loads: Dict[str, int] = {d: 0 for d in driver_ids}

    def allocate(self, delivery_id: str) -> str:
        driver = min(self._loads, key=lambda d: self._loads[d])
        self._loads[driver] += 1
        return driver

    def load_for(self, driver_id: str) -> int:
        return self._loads.get(driver_id, 0)

    def drivers(self) -> List[str]:
        return list(self._loads)
