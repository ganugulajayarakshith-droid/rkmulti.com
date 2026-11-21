"""Tests for M55 AI Governance — ai_usage_cost."""

from __future__ import annotations

import unittest

from modules.m55_ai_governance.ai_usage_cost import AiUsageCost


class AiUsageCostTests(unittest.TestCase):
    def test_cost(self) -> None:
        usage = AiUsageCost(cost_per_call="0.5")
        usage.record("intent", 10)
        usage.record("chat", 4)
        self.assertEqual(usage.total_calls(), 14)
        self.assertEqual(usage.total_cost(), 7)

    def test_negative_calls_raises(self) -> None:
        with self.assertRaises(ValueError):
            AiUsageCost().record("intent", -1)


if __name__ == "__main__":
    unittest.main()
