"""Tests for M19 Returnables — asset_loss."""

from __future__ import annotations

import unittest

from modules.m19_returnables.asset_loss import AssetLoss


class AssetLossTests(unittest.TestCase):
    def test_create(self) -> None:
        loss = AssetLoss(None, "crate", "5", reason="broken")
        self.assertEqual(loss.quantity, 5)

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            AssetLoss(None, "nope", "1")


if __name__ == "__main__":
    unittest.main()
