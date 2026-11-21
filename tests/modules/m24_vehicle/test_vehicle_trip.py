"""Tests for M24 Vehicle — vehicle_trip."""

from __future__ import annotations

import unittest

from modules.m24_vehicle.vehicle_trip import VehicleTrip


class VehicleTripTests(unittest.TestCase):
    def test_create(self) -> None:
        trip = VehicleTrip(None, "v1", distance_km="25.5")
        self.assertEqual(trip.distance_km, 25.5)

    def test_empty_vehicle_raises(self) -> None:
        with self.assertRaises(ValueError):
            VehicleTrip(None, "  ")


if __name__ == "__main__":
    unittest.main()
