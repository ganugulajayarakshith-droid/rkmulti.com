"""Tests for M38 Accounting — trial_balance."""

from __future__ import annotations

import unittest

from modules.m38_accounting.journal_entry import JournalEntry, JournalLine
from modules.m38_accounting.ledger import Ledger
from modules.m38_accounting.trial_balance import TrialBalance


class TrialBalanceTests(unittest.TestCase):
    def test_generate_and_balanced(self) -> None:
        ledger = Ledger()
        ledger.post(JournalEntry("sale", [
            JournalLine("1000", debit="100"),
            JournalLine("4000", credit="100"),
        ]))
        trial = TrialBalance(ledger)
        self.assertTrue(trial.is_balanced)
        self.assertEqual(trial.generate()["1000"]["debit"], "100")
        self.assertEqual(trial.generate()["4000"]["credit"], "100")


if __name__ == "__main__":
    unittest.main()
