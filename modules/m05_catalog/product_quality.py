"""M05 Product Catalog — product_quality.

Purpose
-------
Quality grading for produce/finished goods (A/B/C/premium) with a
graded record per product.

Boundary
--------
* Data/reference only.

Code → tests/modules/m05_catalog/test_product_quality.py · 🔒 locked (M05).
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Dict, List, Optional


class QualityGrade(str, Enum):
    PREMIUM = "premium"
    A = "a"
    B = "b"
    C = "c"

    @classmethod
    def from_value(cls, value: object) -> Optional["QualityGrade"]:
        if isinstance(value, QualityGrade):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "QualityGrade":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"QUAL-0001: unknown grade {value!r}")
        return member


class ProductQuality:
    def __init__(self, product_id: str, grade: str, *, notes: str = "") -> None:
        if not product_id.strip():
            raise ValueError("QUAL-0002: product_id cannot be empty")
        self.product_id = product_id.strip()
        self.grade = QualityGrade.parse(grade).value
        self.notes = notes

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product_id": self.product_id,
            "grade": self.grade,
            "notes": self.notes,
        }
