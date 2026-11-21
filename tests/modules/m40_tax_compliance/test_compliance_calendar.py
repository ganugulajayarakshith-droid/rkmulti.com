"""Tests for M40 Tax — compliance_calendar."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m40_tax_compliance.compliance_calendar import ComplianceCalendar


class ComplianceCalendarTests(unittest.TestCase):
    def test_upcoming_and_overdue(self) -> None:
        calendar = ComplianceCalendar()
        calendar.add("GSTR-1", dt.date(2024, 1, 11))
        calendar.add("GSTR-3B", dt.date(2024, 1, 20))
        calendar.mark_done("GSTR-1")
        self.assertEqual([e.name for e in calendar.upcoming(dt.date(2024, 1, 15))], ["GSTR-3B"])
        self.assertEqual([e.name for e in calendar.overdue(dt.date(2024, 1, 25))], ["GSTR-3B"])

    def test_unknown_event_raises(self) -> None:
        with self.assertRaises(ValueError):
            ComplianceCalendar().mark_done("missing")


if __name__ == "__main__":
    unittest.main()
