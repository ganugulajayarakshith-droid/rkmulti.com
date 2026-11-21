"""Tests for M42 Agents — agent_ledger."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m42_agents.agent_ledger import AgentLedger


class AgentLedgerTests(unittest.TestCase):
    def test_commission_and_payment(self) -> None:
        ledger = AgentLedger()
        ledger.record_commission("a1", "500")
        ledger.record_payment("a1", "200")
        self.assertEqual(ledger.balance("a1"), Decimal("300"))

    def test_invalid_raises(self) -> None:
        ledger = AgentLedger()
        with self.assertRaises(ValueError):
            ledger.record_commission("", "10")
        with self.assertRaises(ValueError):
            ledger.record_commission("a1", "0")


if __name__ == "__main__":
    unittest.main()
