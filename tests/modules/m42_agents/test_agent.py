"""Tests for M42 Agents — agent."""

from __future__ import annotations

import unittest

from modules.m42_agents.agent import Agent


class AgentTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        agent = Agent("Ramesh", "mandi", contact="9876543210")
        self.assertTrue(agent.is_active())
        agent.deactivate()
        self.assertFalse(agent.is_active())
        agent.activate()
        self.assertTrue(agent.is_active())

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Agent("", "mandi")
        with self.assertRaises(ValueError):
            Agent("x", "bogus")


if __name__ == "__main__":
    unittest.main()
