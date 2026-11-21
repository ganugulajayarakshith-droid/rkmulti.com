"""Tests for M59 Central Operations — sop."""

from __future__ import annotations

import unittest

from modules.m59_central_operations.sop import Sop


class SopTests(unittest.TestCase):
    def test_create(self) -> None:
        sop = Sop("SOP1", "Cash Handling", category="finance", content="Do the thing.")
        self.assertEqual(sop.category, "finance")
        self.assertEqual(sop.status, "draft")

    def test_bump_version(self) -> None:
        sop = Sop("SOP1", "Cash Handling", version="1.0")
        self.assertEqual(sop.bump_version(), "1.1")
        self.assertEqual(sop.bump_version(), "1.2")

    def test_invalid_category_raises(self) -> None:
        with self.assertRaises(ValueError):
            Sop("SOP1", "Cash Handling", category="mystery")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            Sop("SOP1", "Cash Handling", status="mystery")

    def test_empty_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            Sop("  ", "Cash Handling")


if __name__ == "__main__":
    unittest.main()
