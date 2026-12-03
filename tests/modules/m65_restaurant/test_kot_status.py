"""Tests for M65 Restaurant — kot_status."""

from __future__ import annotations

import unittest

from modules.m65_restaurant.kot_status import (
    ACTIVE_STATUSES,
    KotStatus,
    can_transition,
    next_statuses,
)


class KotStatusTests(unittest.TestCase):
    def test_parse_is_case_insensitive(self) -> None:
        self.assertEqual(KotStatus.parse("NEW"), KotStatus.NEW)
        self.assertEqual(KotStatus.parse("Out_For_Delivery"), KotStatus.OUT_FOR_DELIVERY)

    def test_unknown_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            KotStatus.parse("nope")

    def test_transition_flow(self) -> None:
        self.assertTrue(can_transition("new", "accepted"))
        self.assertTrue(can_transition("accepted", "preparing"))
        self.assertTrue(can_transition("preparing", "ready"))
        self.assertTrue(can_transition("ready", "out_for_delivery"))
        self.assertTrue(can_transition("out_for_delivery", "delivered"))
        self.assertFalse(can_transition("new", "ready"))  # must advance one step
        self.assertFalse(can_transition("delivered", "accepted"))

    def test_next_statuses(self) -> None:
        self.assertEqual(next_statuses("new"), ["accepted"])
        self.assertEqual(next_statuses("delivered"), [])

    def test_active_statuses_exclude_delivered(self) -> None:
        self.assertEqual(ACTIVE_STATUSES, ["new", "accepted", "preparing", "ready", "out_for_delivery"])


if __name__ == "__main__":
    unittest.main()
