"""M02 Business Management — business_line.

Purpose
-------
Canonical, single source of truth for the seven business lines. Every
transaction (order, bill, stock, payment, alert) is tagged with one of
these values so profit/loss can be sliced business-wise.

Boundary
--------
* Data/reference only. No pricing, stock, or process logic here.
* Validation of business_line values used by every other module.

Code → tests/modules/m02_business/test_business_line.py · 🔒 locked (M02).
"""

from __future__ import annotations

from enum import Enum
from typing import Dict, List, Optional


class BusinessLine(str, Enum):
    """The seven businesses running on one platform."""

    VEG = "veg"
    FRUITS = "fruits"
    KIRANA = "kirana"
    RO_WATER = "ro_water"
    ALKALINE_WATER = "alkaline_water"
    LAUNDRY = "laundry"
    DEHYDRATION = "dehydration"

    @classmethod
    def from_value(cls, value: object) -> Optional["BusinessLine"]:
        """Return the matching member for a raw value, or None if invalid."""
        if isinstance(value, BusinessLine):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "BusinessLine":
        """Like from_value but raises ValueError with a stable error code."""
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"BL-0001: unknown business_line {value!r}")
        return member

    @classmethod
    def is_valid(cls, value: object) -> bool:
        return cls.from_value(value) is not None

    @classmethod
    def all_values(cls) -> List[str]:
        return [member.value for member in cls]

    @property
    def label(self) -> str:
        """Human-readable label."""
        return {
            BusinessLine.VEG: "Veg",
            BusinessLine.FRUITS: "Fruits",
            BusinessLine.KIRANA: "Kirana",
            BusinessLine.RO_WATER: "RO Water",
            BusinessLine.ALKALINE_WATER: "Alkaline Water",
            BusinessLine.LAUNDRY: "Laundry",
            BusinessLine.DEHYDRATION: "Dehydration",
        }[self]

    @property
    def sells(self) -> str:
        """Short description of what the line sells."""
        return {
            BusinessLine.VEG: "loose vegetables",
            BusinessLine.FRUITS: "loose fruits",
            BusinessLine.KIRANA: "packaged goods / grocery",
            BusinessLine.RO_WATER: "RO water cans / bottles",
            BusinessLine.ALKALINE_WATER: "alkaline water cans / bottles",
            BusinessLine.LAUNDRY: "wash / iron / dry-clean / express",
            BusinessLine.DEHYDRATION: "dried veg / fruit products",
        }[self]

    @property
    def is_water(self) -> bool:
        return self in (BusinessLine.RO_WATER, BusinessLine.ALKALINE_WATER)

    @property
    def is_food(self) -> bool:
        return self in (
            BusinessLine.VEG,
            BusinessLine.FRUITS,
            BusinessLine.KIRANA,
            BusinessLine.DEHYDRATION,
        )


# Convenience map: raw string -> label (used by analytics/UI without enum import).
BUSINESS_LINE_LABELS: Dict[str, str] = {m.value: m.label for m in BusinessLine}
