"""Tests for M35 Offers — audience."""

from __future__ import annotations

import unittest

from modules.m35_offers.audience import Audience


class AudienceTests(unittest.TestCase):
    def test_matches(self) -> None:
        audience = Audience("household veg", segments=["household"], business_lines=["veg"], min_purchases=3)
        self.assertTrue(audience.matches(segment="household", business_line="veg", purchase_count=5))
        self.assertFalse(audience.matches(segment="hotel", business_line="veg", purchase_count=5))
        self.assertFalse(audience.matches(segment="household", business_line="veg", purchase_count=2))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Audience("")


if __name__ == "__main__":
    unittest.main()
