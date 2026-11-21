"""M34 Loyalty — reward_redemption.

Purpose
-------
Redeems points for a reward after validating the reward exists and the wallet
has sufficient balance. Records each redemption.

Boundary
--------
* Redemption orchestration only. Balance lives in points_wallet.

Code → tests/modules/m34_loyalty/test_reward_redemption.py · 🔒 locked (M34).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, List, Optional

from modules.m34_loyalty.points_wallet import PointsWallet
from modules.m34_loyalty.reward import Reward, RewardCatalog


class RewardRedemption:
    """One completed redemption record."""

    def __init__(
        self,
        customer_id: str,
        reward_name: str,
        points_cost: int,
        *,
        redemption_id: Optional[str] = None,
        redeemed_at: Optional[dt.datetime] = None,
    ) -> None:
        self.redemption_id = redemption_id or uuid.uuid4().hex
        self.customer_id = customer_id
        self.reward_name = reward_name
        self.points_cost = points_cost
        self.redeemed_at = redeemed_at or dt.datetime.now(dt.timezone.utc)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "redemption_id": self.redemption_id,
            "customer_id": self.customer_id,
            "reward_name": self.reward_name,
            "points_cost": self.points_cost,
            "redeemed_at": self.redeemed_at.isoformat(),
        }


class RewardRedeemer:
    """Validates and performs reward redemptions against a wallet."""

    def __init__(self, wallet: PointsWallet, catalog: RewardCatalog) -> None:
        self.wallet = wallet
        self.catalog = catalog
        self._redemptions: List[RewardRedemption] = []

    def redeem(self, reward_name: str) -> RewardRedemption:
        reward = self.catalog.get(reward_name)
        if reward is None:
            raise ValueError("RR-0001: unknown reward")
        if not self.wallet.can_redeem(reward.points_cost):
            raise ValueError("RR-0002: insufficient points")
        self.wallet.debit(
            reward.points_cost,
            reason=f"redeem {reward.name}",
            business_line=reward.business_line,
        )
        redemption = RewardRedemption(
            self.wallet.customer_id,
            reward.name,
            reward.points_cost,
        )
        self._redemptions.append(redemption)
        return redemption

    def redemptions(self) -> List[RewardRedemption]:
        return list(self._redemptions)

    def __len__(self) -> int:
        return len(self._redemptions)
