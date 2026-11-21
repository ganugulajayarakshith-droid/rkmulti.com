"""M04 Customer Management — customer_segment.

Purpose
-------
Customer segment classification used for pricing, credit, and marketing
targeting.

Boundary
--------
* Reference data only.

Code → tests/modules/m04_customer/test_customer_segment.py · 🔒 locked (M04).
"""

from __future__ import annotations

from enum import Enum
from typing import List, Optional


class CustomerSegment(str, Enum):
    HOUSEHOLD = "household"
    HOTEL = "hotel"
    RESTAURANT = "restaurant"
    OFFICE = "office"
    BULK = "bulk"

    @classmethod
    def from_value(cls, value: object) -> Optional["CustomerSegment"]:
        if isinstance(value, CustomerSegment):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "CustomerSegment":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"CS-0001: unknown segment {value!r}")
        return member

    @classmethod
    def is_valid(cls, value: object) -> bool:
        return cls.from_value(value) is not None

    @classmethod
    def all_values(cls) -> List[str]:
        return [m.value for m in cls]

    @property
    def label(self) -> str:
        return {
            CustomerSegment.HOUSEHOLD: "Household",
            CustomerSegment.HOTEL: "Hotel",
            CustomerSegment.RESTAURANT: "Restaurant",
            CustomerSegment.OFFICE: "Office",
            CustomerSegment.BULK: "Bulk",
        }[self]
