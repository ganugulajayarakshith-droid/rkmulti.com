"""Tests for M17 Laundry — lost_item."""

from __future__ import annotations

import unittest

from modules.m17_laundry.lost_item import LostItem


class LostItemTests(unittest.TestCase):
    def test_resolve(self) -> None:
        item = LostItem("li1", "g1", compensation="200")
        item.resolve()
        self.assertEqual(item.status, "resolved")
        self.assertEqual(item.compensation, 200)


if __name__ == "__main__":
    unittest.main()
