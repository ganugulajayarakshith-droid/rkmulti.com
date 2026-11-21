"""M21 Delivery Intelligence — delay_detector.

Purpose
-------
Detects delayed deliveries against estimates.

Boundary
--------
* Delay detection.

Code → tests/modules/m21_delivery_intelligence/test_delay_detector.py · 🔒 locked (M21).
"""

from __future__ import annotations

from typing import List, Tuple


class DelayDetector:
    def __init__(self, threshold_minutes: int = 15) -> None:
        if threshold_minutes < 0:
            raise ValueError("DD-0001: threshold must be >= 0")
        self.threshold_minutes = threshold_minutes

    def is_delayed(self, actual_minutes: int, estimated_minutes: int) -> bool:
        return (actual_minutes - estimated_minutes) > self.threshold_minutes

    def detect(self, deliveries: List[Tuple[str, int, int]]) -> List[str]:
        """Each delivery is (id, actual_minutes, estimated_minutes)."""
        return [
            did for did, actual, estimated in deliveries if self.is_delayed(actual, estimated)
        ]
