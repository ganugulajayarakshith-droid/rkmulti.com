"""M21 Delivery Intelligence — delivery_batching.

Purpose
-------
Batches deliveries by zone for one-trip efficiency.

Boundary
--------
* Batching data.

Code → tests/modules/m21_delivery_intelligence/test_delivery_batching.py · 🔒 locked (M21).
"""

from __future__ import annotations

from typing import Dict, List


class DeliveryBatching:
    def __init__(self) -> None:
        self._batches: Dict[str, List[str]] = {}

    def add(self, delivery_id: str, zone: str) -> None:
        self._batches.setdefault(zone, [])
        if delivery_id not in self._batches[zone]:
            self._batches[zone].append(delivery_id)

    def batch_for(self, zone: str) -> List[str]:
        return list(self._batches.get(zone, []))

    def batches(self) -> Dict[str, List[str]]:
        return {z: list(ids) for z, ids in self._batches.items()}

    def total_deliveries(self) -> int:
        return sum(len(ids) for ids in self._batches.values())

    def __len__(self) -> int:
        return len(self._batches)
