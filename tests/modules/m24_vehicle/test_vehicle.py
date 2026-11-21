"""Tests for M24 Vehicle — vehicle."""

from __future__ import annotations

import unittest

from modules.m24_vehicle.vehicle import Vehicle


class VehicleTests(unittest.TestCase):
    def test_create(self) -> None:
        vehicle = Vehicle("v1", "TS09AB1234", vehicle_type="tempo", capacity="500")
        self.assertEqual(vehicle.capacity, 500)

    def test_empty_registration_raises(self) -> None:
        with self.assertRaises(ValueError):
            Vehicle("v1", "  ")


if __name__ == "__main__":
    unittest.main()
