"""Tests for M01 Core Kernel — feature_flags."""

from __future__ import annotations

import unittest

from core.feature_flags import FeatureFlags


class FeatureFlagsTests(unittest.TestCase):
    def test_default_enabled(self) -> None:
        flags = FeatureFlags()
        flags.add("x")
        self.assertTrue(flags.is_enabled("x"))

    def test_disabled(self) -> None:
        flags = FeatureFlags()
        flags.add("x", enabled=False)
        self.assertFalse(flags.is_enabled("x"))

    def test_unknown_returns_false(self) -> None:
        flags = FeatureFlags()
        self.assertFalse(flags.is_enabled("nope"))

    def test_rollout(self) -> None:
        flags = FeatureFlags()
        flags.add("x", rollout=0)
        self.assertFalse(flags.is_enabled("x", user_id="u1"))
        flags.set_rollout("x", 100)
        self.assertTrue(flags.is_enabled("x", user_id="u1"))

    def test_allowed_users(self) -> None:
        flags = FeatureFlags()
        flags.add("x", allowed_users=["u1"])
        self.assertTrue(flags.is_enabled("x", user_id="u1"))
        self.assertFalse(flags.is_enabled("x", user_id="u2"))

    def test_allowed_business_lines(self) -> None:
        flags = FeatureFlags()
        flags.add("x", allowed_business_lines=["veg"])
        self.assertTrue(flags.is_enabled("x", business_line="veg"))
        self.assertFalse(flags.is_enabled("x", business_line="laundry"))

    def test_enable_disable(self) -> None:
        flags = FeatureFlags()
        flags.add("x", enabled=False)
        flags.enable("x")
        self.assertTrue(flags.is_enabled("x"))
        flags.disable("x")
        self.assertFalse(flags.is_enabled("x"))


if __name__ == "__main__":
    unittest.main()
