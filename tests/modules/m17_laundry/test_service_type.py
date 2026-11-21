"""Tests for M17 Laundry — service_type."""

from __future__ import annotations

import unittest

from modules.m17_laundry.service_type import ServiceType


class ServiceTypeTests(unittest.TestCase):
    def test_parse(self) -> None:
        self.assertEqual(ServiceType.parse("dry_clean"), ServiceType.DRY_CLEAN)
        with self.assertRaises(ValueError):
            ServiceType.parse("nope")


if __name__ == "__main__":
    unittest.main()
