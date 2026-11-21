"""Tests for M55 AI Governance — ai_model_registry."""

from __future__ import annotations

import unittest

from modules.m55_ai_governance.ai_model_registry import AiModelRegistry


class AiModelRegistryTests(unittest.TestCase):
    def test_register_and_deprecate(self) -> None:
        registry = AiModelRegistry()
        registry.register("m1", "Intent", "1.0")
        registry.register("m2", "Intent", "2.0", status="experimental")
        registry.deprecate("m1")
        self.assertEqual(registry.get("m1")["status"], "deprecated")
        self.assertEqual(len(registry.active()), 0)

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            AiModelRegistry().register("m1", "Intent", "1.0", status="gone")

    def test_unknown_raises(self) -> None:
        with self.assertRaises(KeyError):
            AiModelRegistry().get("missing")


if __name__ == "__main__":
    unittest.main()
