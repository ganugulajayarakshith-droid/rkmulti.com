"""Tests for M47 Equipment — depreciation."""

from __future__ import annotations

import unittest

from modules.m47_equipment.depreciation import Depreciation


class DepreciationTests(unittest.TestCase):
    def test_annual_depreciation(self) -> None:
        dep = Depreciation("1000", "100", 5)
        self.assertEqual(dep.annual_depreciation, 180)
        self.assertEqual(dep.book_value(2), 640)

    def test_book_value_clamps_to_salvage(self) -> None:
        dep = Depreciation("1000", "100", 5)
        self.assertEqual(dep.book_value(10), 100)

    def test_salvage_exceeds_cost_raises(self) -> None:
        with self.assertRaises(ValueError):
            Depreciation("100", "200", 5)


if __name__ == "__main__":
    unittest.main()
