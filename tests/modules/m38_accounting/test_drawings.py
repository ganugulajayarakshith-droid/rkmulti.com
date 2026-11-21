"""Tests for M38 Accounting — drawings."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.drawings import Drawings


class DrawingsTests(unittest.TestCase):
    def test_withdrawals(self) -> None:
        drawings = Drawings("owner-1")
        drawings.withdraw("10000")
        drawings.withdraw("5000")
        self.assertEqual(drawings.total, Decimal("15000"))
        self.assertEqual(len(drawings), 2)

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Drawings().withdraw("-5")


if __name__ == "__main__":
    unittest.main()
