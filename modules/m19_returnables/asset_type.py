"""M19 Returnable Assets — asset_type.

Purpose
-------
Types of returnable assets (water cans, crates, bags).

Boundary
--------
* Reference data only.

Code → tests/modules/m19_returnables/test_asset_type.py · 🔒 locked (M19).
"""

from __future__ import annotations

from enum import Enum
from typing import List, Optional


class AssetType(str, Enum):
    WATER_CAN = "water_can"
    CRATE = "crate"
    BAG = "bag"

    @classmethod
    def from_value(cls, value: object) -> Optional["AssetType"]:
        if isinstance(value, AssetType):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "AssetType":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"AT-0001: unknown asset type {value!r}")
        return member

    @classmethod
    def all_values(cls) -> List[str]:
        return [m.value for m in cls]
