"""M37 Subscription — subscription_pause.

Purpose
-------
Pauses and resumes subscriptions with a reason and optional resume window,
and keeps a history of pause records.

Boundary
--------
* Pause/resume orchestration only.

Code → tests/modules/m37_subscription/test_subscription_pause.py · 🔒 locked (M37).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, List, Optional

from modules.m37_subscription.subscription import Subscription


class PauseRecord:
    """One pause event for a subscription."""

    def __init__(
        self,
        subscription_id: str,
        reason: str,
        *,
        until: Optional[dt.date] = None,
        paused_at: Optional[dt.datetime] = None,
        resumed_at: Optional[dt.datetime] = None,
        pause_id: Optional[str] = None,
    ) -> None:
        if not subscription_id.strip():
            raise ValueError("SP-0001: subscription_id cannot be empty")
        if not reason.strip():
            raise ValueError("SP-0002: reason cannot be empty")
        self.pause_id = pause_id or uuid.uuid4().hex
        self.subscription_id = subscription_id.strip()
        self.reason = reason.strip()
        self.until = until
        self.paused_at = paused_at or dt.datetime.now(dt.timezone.utc)
        self.resumed_at = resumed_at

    def to_dict(self) -> Dict[str, Any]:
        return {
            "pause_id": self.pause_id,
            "subscription_id": self.subscription_id,
            "reason": self.reason,
            "until": self.until.isoformat() if self.until else None,
            "paused_at": self.paused_at.isoformat(),
            "resumed_at": self.resumed_at.isoformat() if self.resumed_at else None,
        }


class SubscriptionPause:
    """Pause/resume service with history."""

    def __init__(self) -> None:
        self._records: List[PauseRecord] = []

    def pause(
        self,
        subscription: Subscription,
        *,
        reason: str,
        until: Optional[dt.date] = None,
    ) -> PauseRecord:
        if not subscription.is_active():
            raise ValueError("SP-0003: only active subscriptions can be paused")
        subscription.pause()
        record = PauseRecord(subscription.subscription_id, reason, until=until)
        self._records.append(record)
        return record

    def resume(self, subscription: Subscription) -> None:
        if subscription.status != "paused":
            raise ValueError("SP-0004: subscription is not paused")
        subscription.resume()
        for record in reversed(self._records):
            if record.subscription_id == subscription.subscription_id and record.resumed_at is None:
                record.resumed_at = dt.datetime.now(dt.timezone.utc)
                break

    def is_paused(self, subscription: Subscription) -> bool:
        return subscription.status == "paused"

    def records(self, subscription_id: Optional[str] = None) -> List[PauseRecord]:
        if subscription_id is None:
            return list(self._records)
        return [r for r in self._records if r.subscription_id == subscription_id]

    def __len__(self) -> int:
        return len(self._records)
