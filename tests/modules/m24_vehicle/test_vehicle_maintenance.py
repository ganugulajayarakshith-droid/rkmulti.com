"""Tests for M24 Vehicle — vehicle_maintenance."""

from __future__ import annotations

import unittest

from modules.m24_vehicle.vehicle_maintenance import VehicleMaintenance


class VehicleMaintenanceTests(unittest.TestCase):
    def test_create(self) -> None:
        maintenance = VehicleMaintenance(None, "v1", maintenance_type="oil_change", cost="1500")
        self.assertEqual(maintenance.cost, 1500)

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            VehicleMaintenance(None, "v1", cost="-1")


if __name__ == "__main__":
    unittest.main()
