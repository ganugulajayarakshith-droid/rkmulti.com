"""Tests for M19 Returnables — deposit_ledger."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m19_returnables.deposit_ledger import DepositLedger


class DepositLedgerTests(unittest.TestCase):
    def test_balance(self) -> None:
        ledger = DepositLedger()
        ledger.collect("c1", "450")
        ledger.refund("c1", "150")
        self.assertEqual(ledger.balance_for("c1"), Decimal("300"))

    def test_outstanding(self) -> None:
        ledger = DepositLedger()
        ledger.collect("c1", "100")
        ledger.collect("c2", "50")
        self.assertEqual(ledger.outstanding(), Decimal("150"))


if __name__ == "__main__":
    unittest.main()
