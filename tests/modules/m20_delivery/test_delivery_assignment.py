"""Tests for M20 Delivery — delivery_assignment."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery_assignment import DeliveryAssignment


class DeliveryAssignmentTests(unittest.TestCase):
    def test_create(self) -> None:
        assignment = DeliveryAssignment(None, "d1", "drv1")
        self.assertEqual(assignment.driver_id, "drv1")

    def test_empty_driver_raises(self) -> None:
        with self.assertRaises(ValueError):
            DeliveryAssignment(None, "d1", "  ")


if __name__ == "__main__":
    unittest.main()
