"""Tests for M42 Agents — market_charges."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m42_agents.market_charges import MarketCharges


class MarketChargesTests(unittest.TestCase):
    def test_total(self) -> None:
        charges = MarketCharges()
        charges.add_charge("loading", "100", business_line="veg")
        charges.add_charge("unloading", "50", business_line="veg")
        self.assertEqual(charges.total, Decimal("150"))
        self.assertEqual(len(charges), 2)

    def test_invalid_raises(self) -> None:
        charges = MarketCharges()
        with self.assertRaises(ValueError):
            charges.add_charge("", "10")
        with self.assertRaises(ValueError):
            charges.add_charge("loading", "0")


if __name__ == "__main__":
    unittest.main()
