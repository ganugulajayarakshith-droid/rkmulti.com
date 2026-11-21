"""Tests for M47 Equipment — machine_log."""

from __future__ import annotations

import unittest

from modules.m47_equipment.machine_log import MachineLog


class MachineLogTests(unittest.TestCase):
    def test_totals(self) -> None:
        log = MachineLog("e1")
        log.record("8", energy_kwh="12")
        log.record("4", energy_kwh="6")
        self.assertEqual(log.total_hours(), 12)
        self.assertEqual(log.total_energy(), 18)
        self.assertEqual(len(log), 2)

    def test_negative_hours_raises(self) -> None:
        with self.assertRaises(ValueError):
            MachineLog("e1").record("-1")


if __name__ == "__main__":
    unittest.main()
