"""M58 Franchise Management — franchise_territory.

Purpose
-------
Geographic exclusivity for a franchisee: a set of pincodes and cities that no
other franchisee may serve.

Boundary
--------
* Reference data + overlap checks. No pricing/process logic.

Code → tests/modules/m58_franchise/test_franchise_territory.py · 🔒 locked (M58).
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

_PINCODE_RE = re.compile(r"^[0-9]{6}$")


class FranchiseTerritory:
    def __init__(
        self,
        territory_id: str,
        name: str,
        *,
        pincodes: Optional[List[str]] = None,
        cities: Optional[List[str]] = None,
        franchise_id: Optional[str] = None,
    ) -> None:
        if not territory_id.strip():
            raise ValueError("FTER-0001: territory_id cannot be empty")
        if not name.strip():
            raise ValueError("FTER-0002: name cannot be empty")
        self.territory_id = territory_id.strip()
        self.name = name.strip()
        self.franchise_id = franchise_id.strip() if franchise_id else None
        self._pincodes: List[str] = []
        self._cities: List[str] = []
        for pincode in pincodes or []:
            self.add_pincode(pincode)
        for city in cities or []:
            self.add_city(city)

    def add_pincode(self, pincode: str) -> str:
        value = pincode.strip()
        if not _PINCODE_RE.match(value):
            raise ValueError(f"FTER-0003: invalid pincode {pincode!r}")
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
            raise ValueError("FTER-0004: city cannot be empty")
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

    def overlaps(self, other: "FranchiseTerritory") -> bool:
        if set(self._pincodes) & set(other._pincodes):
            return True
        return bool(set(self._cities) & set(other._cities))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "territory_id": self.territory_id,
            "name": self.name,
            "franchise_id": self.franchise_id,
            "pincodes": list(self._pincodes),
            "cities": list(self._cities),
        }
