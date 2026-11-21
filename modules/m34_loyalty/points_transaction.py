"""M34 Loyalty — points_transaction.

Purpose
-------
A single credit or debit of loyalty points with reason, business line, and
optional order reference. The wallet records these to build history.

Boundary
--------
* Transaction data only. Balance logic lives in points_wallet.

Code → tests/modules/m34_loyalty/test_points_transaction.py · 🔒 locked (M34).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine


class PointsTransaction:
    """One signed loyalty-points movement."""

    def __init__(
        self,
        customer_id: str,
        points: int,
        *,
        reason: str,
        business_line: str,
        order_id: Optional[str] = None,
        transaction_id: Optional[str] = None,
        created_at: Optional[dt.datetime] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("PTS-0001: customer_id cannot be empty")
        try:
            points_int = int(points)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"PTS-0002: invalid points {points!r}") from exc
        if points_int == 0:
            raise ValueError("PTS-0003: points cannot be zero")
        if not reason.strip():
            raise ValueError("PTS-0004: reason cannot be empty")
        self.customer_id = customer_id.strip()
        self.points = points_int
        self.reason = reason.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.order_id = order_id
        self.transaction_id = transaction_id or uuid.uuid4().hex
        self.created_at = created_at or dt.datetime.now(dt.timezone.utc)

    @property
    def is_credit(self) -> bool:
        return self.points > 0

    @property
    def is_debit(self) -> bool:
        return self.points < 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "transaction_id": self.transaction_id,
            "customer_id": self.customer_id,
            "points": self.points,
            "reason": self.reason,
            "business_line": self.business_line,
            "order_id": self.order_id,
            "created_at": self.created_at.isoformat(),
        }
