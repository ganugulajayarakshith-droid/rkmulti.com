"""M34 Loyalty — loyalty_calculator.

Purpose
-------
Converts spend into loyalty points using points-per-rupee, the customer's
tier multiplier, and a streak bonus. One wallet across all seven businesses.

Boundary
--------
* Earning math only. Never mutates a wallet.

Code → tests/modules/m34_loyalty/test_loyalty_calculator.py · 🔒 locked (M34).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Optional

from modules.m34_loyalty.loyalty_tier import LoyaltyTier, LoyaltyTierCatalog


class LoyaltyCalculator:
    """Calculates points earned from a purchase."""

    def __init__(
        self,
        points_per_rupee: object = "1",
        catalog: Optional[LoyaltyTierCatalog] = None,
    ) -> None:
        ppr = self._to_decimal(points_per_rupee)
        if ppr <= 0:
            raise ValueError("LC-0001: points_per_rupee must be positive")
        self.points_per_rupee = ppr
        self.catalog = catalog or LoyaltyTierCatalog()

    @staticmethod
    def _to_decimal(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"LC-0002: invalid decimal {value!r}") from exc

    def tier_for(self, points_balance: int) -> LoyaltyTier:
        return self.catalog.tier_for(points_balance)

    def earn_points(self, spend: object, *, points_balance: int = 0, streak_days: int = 0) -> int:
        spend_dec = self._to_decimal(spend)
        if spend_dec < 0:
            raise ValueError("LC-0003: spend cannot be negative")
        tier = self.tier_for(points_balance)
        streak_days = max(0, min(int(streak_days), 7))
        streak_bonus = Decimal(streak_days) / Decimal("100")
        total = (
            spend_dec
            * self.points_per_rupee
            * tier.multiplier
            * (Decimal("1") + streak_bonus)
        )
        return int(total.to_integral_value(rounding=ROUND_HALF_UP))
