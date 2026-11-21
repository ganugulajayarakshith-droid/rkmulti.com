"""M34 Loyalty — loyalty_tier.

Purpose
-------
Loyalty tiers with point thresholds and earning multipliers (bronze, silver,
gold, platinum). The catalog resolves a balance to its tier.

Boundary
--------
* Tier reference + lookup only. Earning math lives in loyalty_calculator.

Code → tests/modules/m34_loyalty/test_loyalty_tier.py · 🔒 locked (M34).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

DEFAULT_TIERS = [
    ("bronze", 0, "1.0"),
    ("silver", 500, "1.25"),
    ("gold", 2000, "1.5"),
    ("platinum", 5000, "2.0"),
]


class LoyaltyTier:
    """A named tier with a minimum balance and earning multiplier."""

    def __init__(
        self,
        name: str,
        min_points: int,
        multiplier: object,
        *,
        benefits: Optional[List[str]] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("LT-0001: name cannot be empty")
        try:
            min_int = int(min_points)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"LT-0002: invalid min_points {min_points!r}") from exc
        if min_int < 0:
            raise ValueError("LT-0003: min_points cannot be negative")
        try:
            mult = Decimal(str(multiplier))
        except InvalidOperation as exc:
            raise ValueError(f"LT-0004: invalid multiplier {multiplier!r}") from exc
        if mult <= 0:
            raise ValueError("LT-0005: multiplier must be positive")
        self.name = name.strip()
        self.min_points = min_int
        self.multiplier = mult
        self.benefits = list(benefits or [])

    def matches(self, points: int) -> bool:
        return points >= self.min_points

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "min_points": self.min_points,
            "multiplier": str(self.multiplier),
            "benefits": list(self.benefits),
        }


class LoyaltyTierCatalog:
    """Resolves a points balance to the highest matching tier."""

    def __init__(self, tiers: Optional[List[LoyaltyTier]] = None) -> None:
        self._tiers: Dict[str, LoyaltyTier] = {}
        for tier in tiers if tiers is not None else self._defaults():
            self.add(tier)

    @staticmethod
    def _defaults() -> List[LoyaltyTier]:
        return [LoyaltyTier(name, min_points, multiplier) for name, min_points, multiplier in DEFAULT_TIERS]

    def add(self, tier: LoyaltyTier) -> LoyaltyTier:
        if not isinstance(tier, LoyaltyTier):
            raise TypeError("LT-0006: expected LoyaltyTier")
        self._tiers[tier.name] = tier
        return tier

    def get(self, name: str) -> Optional[LoyaltyTier]:
        return self._tiers.get(name)

    def tier_for(self, points: int) -> LoyaltyTier:
        matching = [t for t in self._tiers.values() if t.matches(points)]
        if not matching:
            raise ValueError("LT-0007: no tier matches (catalog must include a base tier)")
        return max(matching, key=lambda t: t.min_points)

    def to_dict(self) -> Dict[str, Any]:
        return {name: tier.to_dict() for name, tier in self._tiers.items()}

    def __len__(self) -> int:
        return len(self._tiers)
