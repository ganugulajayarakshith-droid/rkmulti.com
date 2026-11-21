"""Tests for M24 Vehicle — vehicle_rental."""

from __future__ import annotations

import unittest

from modules.m24_vehicle.vehicle_rental import VehicleRental


class VehicleRentalTests(unittest.TestCase):
    def test_duration(self) -> None:
        rental = VehicleRental("r1", "v1", start_date="2026-10-01", end_date="2026-10-05", cost="5000")
        self.assertEqual(rental.duration_days(), 5)


if __name__ == "__main__":
    unittest.main()
