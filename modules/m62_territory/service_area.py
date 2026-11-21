"""M62 Territory & Service Areas — service_area.

Purpose
-------
A named geographic service area defined by pincodes and cities.

Boundary
--------
* Reference data + validation. No delivery logic.

Code → tests/modules/m62_territory/test_service_area.py · 🔒 locked (M62).
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

_PINCODE_RE = re.compile(r"^[0-9]{6}$")


class ServiceArea:
    def __init__(self, area_id: str, name: str, *, pincodes: Optional[List[str]] = None, cities: Optional[List[str]] = None) -> None:
        if not area_id.strip():
            raise ValueError("SAR-0001: area_id cannot be empty")
        if not name.strip():
            raise ValueError("SAR-0002: name cannot be empty")
        self.area_id = area_id.strip()
        self.name = name.strip()
        self._pincodes: List[str] = []
        self._cities: List[str] = []
        for pincode in pincodes or []:
            self.add_pincode(pincode)
        for city in cities or []:
            self.add_city(city)

    def add_pincode(self, pincode: str) -> str:
        value = pincode.strip()
        if not _PINCODE_RE.match(value):
            raise ValueError(f"SAR-0003: invalid pincode {pincode!r}")
        if value not in self._pincodes:
            self._pincodes.append(value)
        return value

    def remove_pincode(self, pincode: str) -> bool:
        value = pincode.strip()
        if value in self._pincodes:
            self._pincodes.remove(value)
            return True
        return False

    def add_city(self, city: str) -> str:
        value = city.strip().lower()
        if not value:
            raise ValueError("SAR-0004: city cannot be empty")
        if value not in self._cities:
            self._cities.append(value)
        return value

    def remove_city(self, city: str) -> bool:
        value = city.strip().lower()
        if value in self._cities:
            self._cities.remove(value)
            return True
        return False

    def contains_pincode(self, pincode: str) -> bool:
        return pincode.strip() in self._pincodes

    def contains_city(self, city: str) -> bool:
        return city.strip().lower() in self._cities

    def pincodes(self) -> List[str]:
        return list(self._pincodes)

    def cities(self) -> List[str]:
        return list(self._cities)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "area_id": self.area_id,
            "name": self.name,
            "pincodes": list(self._pincodes),
            "cities": list(self._cities),
        }
