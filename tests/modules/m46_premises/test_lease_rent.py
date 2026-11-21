"""Tests for M46 Premises — lease_rent."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m46_premises.lease_rent import LeaseRent


class LeaseRentTests(unittest.TestCase):
    def test_outstanding(self) -> None:
        lease = LeaseRent("p1", "1000", start_date=dt.date(2024, 1, 1))
        self.assertEqual(lease.rent_due(dt.date(2024, 4, 1)), 3000)
        lease.record_payment("2000")
        self.assertEqual(lease.outstanding(dt.date(2024, 4, 1)), 1000)

    def test_date_before_start_raises(self) -> None:
        lease = LeaseRent("p1", "1000", start_date=dt.date(2024, 1, 1))
        with self.assertRaises(ValueError):
            lease.months_elapsed(dt.date(2023, 12, 1))

    def test_zero_rent_raises(self) -> None:
        with self.assertRaises(ValueError):
            LeaseRent("p1", "0")


if __name__ == "__main__":
    unittest.main()
