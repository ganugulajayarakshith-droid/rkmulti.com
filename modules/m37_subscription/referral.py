"""M37 Subscription — referral.

Purpose
-------
Referral records between a referrer and referee with reward and lifecycle
status (pending → completed → rewarded / expired).

Boundary
--------
* Referral data + status transitions only.

Code → tests/modules/m37_subscription/test_referral.py · 🔒 locked (M37).
"""

from __future__ import annotations

import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_VALID_STATUSES = {"pending", "completed", "rewarded", "expired"}


class Referral:
    """A single referral."""

    def __init__(
        self,
        referrer_id: str,
        referee_id: str,
        *,
        reward_credit: object = "0",
        reward_type: str = "points",
        status: str = "pending",
        referral_id: Optional[str] = None,
    ) -> None:
        if not referrer_id.strip():
            raise ValueError("RF-0001: referrer_id cannot be empty")
        if not referee_id.strip():
            raise ValueError("RF-0002: referee_id cannot be empty")
        if referrer_id.strip() == referee_id.strip():
            raise ValueError("RF-0003: referrer and referee must differ")
        if status not in _VALID_STATUSES:
            raise ValueError(f"RF-0004: invalid status {status!r}")
        try:
            reward = Decimal(str(reward_credit))
        except InvalidOperation as exc:
            raise ValueError(f"RF-0005: invalid reward_credit {reward_credit!r}") from exc
        if reward < 0:
            raise ValueError("RF-0006: reward_credit cannot be negative")
        self.referral_id = referral_id or uuid.uuid4().hex
        self.referrer_id = referrer_id.strip()
        self.referee_id = referee_id.strip()
        self.reward_credit = reward
        self.reward_type = reward_type
        self.status = status

    def complete(self) -> None:
        self.status = "completed"

    def reward(self) -> None:
        self.status = "rewarded"

    def expire(self) -> None:
        self.status = "expired"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "referral_id": self.referral_id,
            "referrer_id": self.referrer_id,
            "referee_id": self.referee_id,
            "reward_credit": str(self.reward_credit),
            "reward_type": self.reward_type,
            "status": self.status,
        }


class ReferralStore:
    """Registry of referrals."""

    def __init__(self) -> None:
        self._referrals: Dict[str, Referral] = {}

    def add(self, referral: Referral) -> Referral:
        if not isinstance(referral, Referral):
            raise TypeError("RF-0007: expected Referral")
        self._referrals[referral.referral_id] = referral
        return referral

    def get(self, referral_id: str) -> Optional[Referral]:
        return self._referrals.get(referral_id)

    def for_referrer(self, referrer_id: str) -> List[Referral]:
        return [r for r in self._referrals.values() if r.referrer_id == referrer_id]

    def pending(self) -> List[Referral]:
        return [r for r in self._referrals.values() if r.status == "pending"]

    def to_dict(self) -> Dict[str, Any]:
        return {rid: r.to_dict() for rid, r in self._referrals.items()}

    def __len__(self) -> int:
        return len(self._referrals)
