"""Tests for M35 Offers — campaign_analytics."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m35_offers.campaign_analytics import CampaignAnalytics


class CampaignAnalyticsTests(unittest.TestCase):
    def test_conversion_rate(self) -> None:
        analytics = CampaignAnalytics("Diwali")
        analytics.record_impression(100)
        analytics.record_redemption(25)
        self.assertEqual(analytics.conversion_rate, Decimal("0.2500"))

    def test_zero_impressions(self) -> None:
        analytics = CampaignAnalytics("x")
        self.assertEqual(analytics.conversion_rate, Decimal("0"))

    def test_negative_count_raises(self) -> None:
        with self.assertRaises(ValueError):
            CampaignAnalytics("x").record_impression(-1)


if __name__ == "__main__":
    unittest.main()
