"""M34 Loyalty — reward.

Purpose
-------
Reward catalogue entries that a customer can redeem points for (free item,
discount, delivery waiver, etc.), tagged to a business line.

Boundary
--------
* Reward reference only. Redemption logic lives in reward_redemption.

Code → tests/modules/m34_loyalty/test_reward.py · 🔒 locked (M34).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine


class Reward:
    """A redeemable reward."""

    def __init__(
        self,
        name: str,
        points_cost: int,
        *,
        business_line: str = "veg",
        description: str = "",
    ) -> None:
        if not name.strip():
            raise ValueError("RW-0001: name cannot be empty")
        try:
            cost = int(points_cost)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"RW-0002: invalid points_cost {points_cost!r}") from exc
        if cost <= 0:
            raise ValueError("RW-0003: points_cost must be positive")
        self.name = name.strip()
        self.points_cost = cost
        self.business_line = BusinessLine.parse(business_line).value
        self.description = description

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "points_cost": self.points_cost,
            "business_line": self.business_line,
            "description": self.description,
        }


class RewardCatalog:
    """A registry of rewards by name."""

    def __init__(self, rewards: Optional[List[Reward]] = None) -> None:
        self._rewards: Dict[str, Reward] = {}
        for reward in rewards or []:
            self.add(reward)

    def add(self, reward: Reward) -> Reward:
        if not isinstance(reward, Reward):
            raise TypeError("RW-0004: expected Reward")
        self._rewards[reward.name] = reward
        return reward

    def get(self, name: str) -> Optional[Reward]:
        return self._rewards.get(name)

    def all(self) -> List[Reward]:
        return list(self._rewards.values())

    def to_dict(self) -> Dict[str, Any]:
        return {name: reward.to_dict() for name, reward in self._rewards.items()}

    def __len__(self) -> int:
        return len(self._rewards)
