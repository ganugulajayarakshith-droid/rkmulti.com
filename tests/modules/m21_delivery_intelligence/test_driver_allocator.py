"""Tests for M21 Delivery Intelligence — driver_allocator."""

from __future__ import annotations

import unittest

from modules.m21_delivery_intelligence.driver_allocator import DriverAllocator


class DriverAllocatorTests(unittest.TestCase):
    def test_allocate_least_loaded(self) -> None:
        allocator = DriverAllocator(["drv1", "drv2"])
        self.assertEqual(allocator.allocate("d1"), "drv1")
        self.assertEqual(allocator.allocate("d2"), "drv2")
        self.assertEqual(allocator.allocate("d3"), "drv1")

    def test_no_drivers_raises(self) -> None:
        with self.assertRaises(ValueError):
            DriverAllocator([])


if __name__ == "__main__":
    unittest.main()
