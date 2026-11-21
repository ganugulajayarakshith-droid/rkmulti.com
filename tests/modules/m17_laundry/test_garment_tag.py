"""Tests for M17 Laundry — garment_tag."""

from __future__ import annotations

import unittest

from modules.m17_laundry.garment_tag import GarmentTag


class GarmentTagTests(unittest.TestCase):
    def test_mark(self) -> None:
        tag = GarmentTag("t1", "g1")
        tag.mark("attached")
        self.assertEqual(tag.status, "attached")

    def test_invalid_status_raises(self) -> None:
        tag = GarmentTag("t1", "g1")
        with self.assertRaises(ValueError):
            tag.mark("nope")


if __name__ == "__main__":
    unittest.main()
