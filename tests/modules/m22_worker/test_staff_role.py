"""Tests for M22 Worker — staff_role."""

from __future__ import annotations

import unittest

from modules.m22_worker.staff_role import StaffRole


class StaffRoleTests(unittest.TestCase):
    def test_parse(self) -> None:
        self.assertEqual(StaffRole.parse("DELIVERY"), StaffRole.DELIVERY)
        with self.assertRaises(ValueError):
            StaffRole.parse("nope")


if __name__ == "__main__":
    unittest.main()
