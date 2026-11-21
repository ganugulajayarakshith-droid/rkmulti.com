"""Tests for M19 Returnables — asset_type."""

from __future__ import annotations

import unittest

from modules.m19_returnables.asset_type import AssetType


class AssetTypeTests(unittest.TestCase):
    def test_parse(self) -> None:
        self.assertEqual(AssetType.parse("WATER_CAN"), AssetType.WATER_CAN)
        with self.assertRaises(ValueError):
            AssetType.parse("nope")


if __name__ == "__main__":
    unittest.main()
