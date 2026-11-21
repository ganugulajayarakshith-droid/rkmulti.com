"""Tests for M16 Water Operations — can_filling."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m16_water.can_filling import CanFilling


class CanFillingTests(unittest.TestCase):
    def test_total_litres(self) -> None:
        filling = CanFilling("f1", "b1", cans_filled="50", can_capacity_litres="20")
        self.assertEqual(filling.total_litres, Decimal("1000"))

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            CanFilling("f1", "b1", cans_filled="-1")


if __name__ == "__main__":
    unittest.main()
