"""Tests for M15 Production — packaging_run."""

from __future__ import annotations

import unittest

from modules.m15_production.packaging_run import PackagingRun


class PackagingRunTests(unittest.TestCase):
    def test_create(self) -> None:
        run = PackagingRun("r1", "b1", packages_produced="100")
        self.assertEqual(run.packages_produced, 100)

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            PackagingRun("r1", "b1", packages_produced="-1")


if __name__ == "__main__":
    unittest.main()
