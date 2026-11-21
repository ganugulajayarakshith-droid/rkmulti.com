"""M35 Offers — audience.

Purpose
-------
Target audience definition for campaigns: customer segments, business lines,
and minimum purchase history.

Boundary
--------
* Audience matching only.

Code → tests/modules/m35_offers/test_audience.py · 🔒 locked (M35).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional


class Audience:
    """A target segment definition."""

    def __init__(
        self,
        name: str,
        *,
        segments: Optional[List[str]] = None,
        business_lines: Optional[List[str]] = None,
        min_purchases: Optional[int] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("AU-0001: name cannot be empty")
        self.name = name.strip()
        self.segments = list(segments) if segments else None
        self.business_lines = list(business_lines) if business_lines else None
        self.min_purchases = min_purchases

    def matches(
        self,
        *,
        segment: Optional[str] = None,
        business_line: Optional[str] = None,
        purchase_count: Optional[int] = None,
    ) -> bool:
        if self.segments and segment not in self.segments:
            return False
        if self.business_lines and business_line not in self.business_lines:
            return False
        if self.min_purchases is not None and (
            purchase_count is None or purchase_count < self.min_purchases
        ):
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "segments": self.segments,
            "business_lines": self.business_lines,
            "min_purchases": self.min_purchases,
        }
