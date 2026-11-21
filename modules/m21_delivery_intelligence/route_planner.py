"""M21 Delivery Intelligence — route_planner.

Purpose
-------
Plans a delivery route using nearest-neighbour over 2D coordinates.

Boundary
--------
* Route planning heuristic. No business logic.

Code → tests/modules/m21_delivery_intelligence/test_route_planner.py · 🔒 locked (M21).
"""

from __future__ import annotations

import math
from typing import Dict, List, Tuple


class RoutePlanner:
    def __init__(self) -> None:
        self._stops: Dict[str, Tuple[float, float]] = {}

    def add_stop(self, stop_id: str, x: float, y: float) -> None:
        if not stop_id.strip():
            raise ValueError("RP-0001: stop_id cannot be empty")
        self._stops[stop_id.strip()] = (float(x), float(y))

    @staticmethod
    def _distance(a: Tuple[float, float], b: Tuple[float, float]) -> float:
        return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

    def plan(self, start: Tuple[float, float] = (0.0, 0.0)) -> List[str]:
        remaining = dict(self._stops)
        route: List[str] = []
        current = start
        while remaining:
            next_id = min(remaining, key=lambda sid: self._distance(current, remaining[sid]))
            route.append(next_id)
            current = remaining.pop(next_id)
        return route

    def total_distance(self, start: Tuple[float, float] = (0.0, 0.0)) -> float:
        route = self.plan(start)
        total = 0.0
        current = start
        for stop_id in route:
            total += self._distance(current, self._stops[stop_id])
            current = self._stops[stop_id]
        return round(total, 4)

    def __len__(self) -> int:
        return len(self._stops)
