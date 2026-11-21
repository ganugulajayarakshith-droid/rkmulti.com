"""Tests for M38 Accounting — cash_flow_statement."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.cash_flow_statement import CashFlowStatement


class CashFlowStatementTests(unittest.TestCase):
    def test_net_cash_flow(self) -> None:
        statement = CashFlowStatement(operating="1000", investing="-300", financing="200")
        self.assertEqual(statement.net_cash_flow, Decimal("900"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CashFlowStatement(operating="abc")


if __name__ == "__main__":
    unittest.main()
