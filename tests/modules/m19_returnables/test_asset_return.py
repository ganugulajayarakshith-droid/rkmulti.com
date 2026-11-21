"""Tests for M19 Returnables — asset_return."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m19_returnables.asset_return import AssetReturn


class AssetReturnTests(unittest.TestCase):
    def test_refund_total(self) -> None:
        ret = AssetReturn(None, "issue1", quantity="2", refund_per_unit="150")
        self.assertEqual(ret.refund_total, Decimal("300"))


if __name__ == "__main__":
    unittest.main()
