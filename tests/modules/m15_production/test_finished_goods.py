"""Tests for M15 Production — finished_goods."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m15_production.finished_goods import FinishedGoods


class FinishedGoodsTests(unittest.TestCase):
    def test_add_remove(self) -> None:
        goods = FinishedGoods()
        goods.add("p1", "100")
        self.assertEqual(goods.remove("p1", "30"), Decimal("70"))
        with self.assertRaises(ValueError):
            goods.remove("p1", "1000")


if __name__ == "__main__":
    unittest.main()
