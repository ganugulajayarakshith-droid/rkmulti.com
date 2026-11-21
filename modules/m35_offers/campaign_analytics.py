"""M35 Offers — campaign_analytics.

Purpose
-------
Tracks impressions and redemptions per campaign and computes conversion rate.

Boundary
--------
* Analytics counters only.

Code → tests/modules/m35_offers/test_campaign_analytics.py · 🔒 locked (M35).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict


class CampaignAnalytics:
    """Impression / redemption counters for one campaign."""

    def __init__(self, campaign_name: str) -> None:
        if not campaign_name.strip():
            raise ValueError("CA-0001: campaign_name cannot be empty")
        self.campaign_name = campaign_name.strip()
        self.impressions = 0
        self.redemptions = 0

    def record_impression(self, count: int = 1) -> None:
        if count < 0:
            raise ValueError("CA-0002: count cannot be negative")
        self.impressions += count

    def record_redemption(self, count: int = 1) -> None:
        if count < 0:
            raise ValueError("CA-0002: count cannot be negative")
        self.redemptions += count

    @property
    def conversion_rate(self) -> Decimal:
        if self.impressions == 0:
            return Decimal("0")
        return (Decimal(self.redemptions) / Decimal(self.impressions)).quantize(Decimal("0.0001"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "campaign_name": self.campaign_name,
            "impressions": self.impressions,
            "redemptions": self.redemptions,
            "conversion_rate": str(self.conversion_rate),
        }
