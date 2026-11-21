"""Tests for M17 Laundry — damage_claim."""

from __future__ import annotations

import unittest

from modules.m17_laundry.damage_claim import DamageClaim


class DamageClaimTests(unittest.TestCase):
    def test_resolve(self) -> None:
        claim = DamageClaim("c1", "g1", "100")
        claim.resolve()
        self.assertEqual(claim.status, "resolved")

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            DamageClaim("c1", "g1", "-1")


if __name__ == "__main__":
    unittest.main()
