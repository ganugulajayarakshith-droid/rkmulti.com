"""Tests for M34 Loyalty — reward."""

from __future__ import annotations

import unittest

from modules.m34_loyalty.reward import Reward, RewardCatalog


class RewardTests(unittest.TestCase):
    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Reward("", 100)
        with self.assertRaises(ValueError):
            Reward("free can", 0)
        with self.assertRaises(ValueError):
            Reward("free can", 100, business_line="unknown")


class RewardCatalogTests(unittest.TestCase):
    def test_add_and_get(self) -> None:
        catalog = RewardCatalog()
        catalog.add(Reward("free water can", 200, business_line="ro_water"))
        self.assertEqual(catalog.get("free water can").points_cost, 200)
        self.assertEqual(len(catalog), 1)
        self.assertIsNone(catalog.get("missing"))


if __name__ == "__main__":
    unittest.main()
