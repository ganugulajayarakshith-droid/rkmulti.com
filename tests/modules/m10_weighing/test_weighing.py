"""Tests for M10 Weighing — weighing."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m10_weighing.weighing import new_weighing


class WeighingTests(unittest.TestCase):
    def test_variance(self) -> None:
        weighing = new_weighing("item1", "2.0", "2.2")
        self.assertEqual(weighing.variance, Decimal("0.2"))

    def test_to_dict(self) -> None:
        data = new_weighing("item1", "2.0", "2.2").to_dict()
        self.assertEqual(data["actual_weight"], "2.2")


if __name__ == "__main__":
    unittest.main()
