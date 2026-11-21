"""Tests for M34 Loyalty — reward_redemption."""

from __future__ import annotations

import unittest

from modules.m34_loyalty.points_wallet import PointsWallet
from modules.m34_loyalty.reward import Reward, RewardCatalog
from modules.m34_loyalty.reward_redemption import RewardRedeemer


class RewardRedeemerTests(unittest.TestCase):
    def _setup(self):
        wallet = PointsWallet("c1", 500)
        catalog = RewardCatalog([Reward("free can", 200, business_line="ro_water")])
        return wallet, RewardRedeemer(wallet, catalog)

    def test_redeem(self) -> None:
        wallet, redeemer = self._setup()
        redemption = redeemer.redeem("free can")
        self.assertEqual(redemption.reward_name, "free can")
        self.assertEqual(wallet.balance, 300)
        self.assertEqual(len(redeemer), 1)

    def test_unknown_reward_raises(self) -> None:
        _, redeemer = self._setup()
        with self.assertRaises(ValueError):
            redeemer.redeem("missing")

    def test_insufficient_points_raises(self) -> None:
        wallet = PointsWallet("c1", 100)
        catalog = RewardCatalog([Reward("free can", 200, business_line="ro_water")])
        redeemer = RewardRedeemer(wallet, catalog)
        with self.assertRaises(ValueError):
            redeemer.redeem("free can")


if __name__ == "__main__":
    unittest.main()
