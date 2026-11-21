"""Tests for M35 Offers — campaign."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m35_offers.campaign import Campaign
from modules.m35_offers.offer import Offer


class CampaignTests(unittest.TestCase):
    def test_add_offers_and_active(self) -> None:
        campaign = Campaign("Diwali", valid_from=dt.date(2024, 11, 1), valid_to=dt.date(2024, 11, 15))
        campaign.add_offer(Offer("flat 20", "flat", "20"))
        self.assertEqual(len(campaign.offers()), 1)
        self.assertTrue(campaign.is_active(dt.date(2024, 11, 5)))
        self.assertFalse(campaign.is_active(dt.date(2024, 12, 1)))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Campaign("")
        with self.assertRaises(TypeError):
            Campaign("x").add_offer("not-an-offer")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
