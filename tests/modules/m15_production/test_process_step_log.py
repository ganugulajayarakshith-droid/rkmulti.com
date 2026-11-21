"""Tests for M15 Production — process_step_log."""

from __future__ import annotations

import unittest

from modules.m15_production.process_step_log import ProcessStepLog


class ProcessStepLogTests(unittest.TestCase):
    def test_log(self) -> None:
        log = ProcessStepLog()
        log.log("b1", "QC", "checked")
        log.log("b1", "Dehydrate")
        self.assertEqual(len(log.steps_for("b1")), 2)

    def test_empty_step_raises(self) -> None:
        log = ProcessStepLog()
        with self.assertRaises(ValueError):
            log.log("b1", "  ")


if __name__ == "__main__":
    unittest.main()
