"""Tests for M64 Franchise Governance — policy."""

from __future__ import annotations

import unittest

from modules.m64_franchise_governance.policy import Policy


class PolicyTests(unittest.TestCase):
    def test_create(self) -> None:
        policy = Policy("P1", "Brand Usage", category="brand", mandatory=True)
        self.assertEqual(policy.category, "brand")
        self.assertTrue(policy.mandatory)

    def test_bump_version(self) -> None:
        policy = Policy("P1", "Brand Usage", version="2.0")
        self.assertEqual(policy.bump_version(), "2.1")

    def test_invalid_category_raises(self) -> None:
        with self.assertRaises(ValueError):
            Policy("P1", "Brand Usage", category="mystery")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            Policy("P1", "Brand Usage", status="mystery")

    def test_empty_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            Policy("  ", "Brand Usage")


if __name__ == "__main__":
    unittest.main()
