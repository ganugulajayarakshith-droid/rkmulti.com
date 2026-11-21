"""M58 Franchise Management — royalty.

Purpose
-------
Progressive-slab royalty computation on franchisee revenue, floored by a
minimum guarantee.

Boundary
--------
* Calculation only. Rates/amounts use Decimal.

Code → tests/modules/m58_franchise/test_royalty.py · 🔒 locked (M58).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, List, Optional

_ZERO = Decimal("0")
_HUNDRED = Decimal("100")
_PAISE = Decimal("0.01")


@dataclass
class RoyaltyTier:
    threshold: Decimal
    rate: Decimal  # percentage for revenue at/above this threshold


class RoyaltyCalculator:
    def __init__(
        self,
        base_rate: object,
        *,
        minimum_guarantee: object = "0",
        tiers: Optional[List[RoyaltyTier]] = None,
    ) -> None:
        base = Decimal(str(base_rate))
        if base < 0 or base > 100:
            raise ValueError("ROY-0001: base_rate must be between 0 and 100")
        guarantee = Decimal(str(minimum_guarantee))
        if guarantee < 0:
            raise ValueError("ROY-0003: minimum_guarantee cannot be negative")
        self.base_rate = base
        self.minimum_guarantee = guarantee
        self._tiers: List[RoyaltyTier] = []
        for tier in tiers or []:
            self.add_tier(tier)

    def add_tier(self, tier: RoyaltyTier) -> None:
        if tier.threshold <= 0:
            raise ValueError("ROY-0004: tier threshold must be > 0")
        if tier.rate < 0 or tier.rate > 100:
            raise ValueError("ROY-0005: tier rate must be between 0 and 100")
        self._tiers.append(tier)
        self._tiers.sort(key=lambda item: item.threshold)

    def royalty_for(self, revenue: object) -> Decimal:
        rev = Decimal(str(revenue))
        if rev < 0:
            raise ValueError("ROY-0002: revenue cannot be negative")
        if rev == 0:
            return _ZERO
        royalty = _ZERO
        remaining = rev
        previous = _ZERO
        rate = self.base_rate
        for tier in self._tiers:
            band = min(remaining, tier.threshold - previous)
            if band <= 0:
                break
            royalty += band * rate / _HUNDRED
            remaining -= band
            previous = tier.threshold
            rate = tier.rate
        if remaining > 0:
            royalty += remaining * rate / _HUNDRED
        royalty = royalty.quantize(_PAISE)
        return max(royalty, self.minimum_guarantee)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "base_rate": str(self.base_rate),
            "minimum_guarantee": str(self.minimum_guarantee),
            "tiers": [{"threshold": str(t.threshold), "rate": str(t.rate)} for t in self._tiers],
        }
