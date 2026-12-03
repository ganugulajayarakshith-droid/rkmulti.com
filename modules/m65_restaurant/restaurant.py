"""M65 Restaurant — restaurant.

Purpose
-------
A restaurant outlet: identity, name, service area, open state, and prep time.

Boundary
--------
* Data + light validation only. No persistence.
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class Restaurant:
    def __init__(
        self,
        restaurant_id: str,
        name: str,
        *,
        area: Optional[str] = None,
        is_open: bool = True,
        prep_time_mins: int = 0,
    ) -> None:
        if not restaurant_id.strip():
            raise ValueError("RST-0001: restaurant_id cannot be empty")
        if not name.strip():
            raise ValueError("RST-0002: name cannot be empty")
        if prep_time_mins < 0:
            raise ValueError("RST-0003: prep_time_mins cannot be negative")
        self.restaurant_id = restaurant_id.strip()
        self.name = name.strip()
        self.area = area
        self.is_open = is_open
        self.prep_time_mins = prep_time_mins

    def to_dict(self) -> Dict[str, Any]:
        return {
            "restaurant_id": self.restaurant_id,
            "name": self.name,
            "area": self.area,
            "is_open": self.is_open,
            "prep_time_mins": self.prep_time_mins,
        }
