"""Tests for M57 Organization & Branch Engine — branch_capacity."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m57_organization.branch_capacity import CapacityRegistry


class BranchCapacityTests(unittest.TestCase):
    def test_set_and_get(self) -> None:
        registry = CapacityRegistry()
        capacity = registry.set_capacity(
            "B001",
            max_storage_kg="1000",
            max_orders_per_day=200,
            delivery_radius_km="15",
            workforce=8,
        )
        self.assertEqual(capacity.max_storage_kg, Decimal("1000"))
        self.assertEqual(registry.get("B001"), capacity)

    def test_can_accept(self) -> None:
        registry = CapacityRegistry()
        registry.set_capacity(
            "B001",
            max_storage_kg="1000",
            max_orders_per_day=200,
            delivery_radius_km="15",
            workforce=8,
        )
        self.assertTrue(registry.can_accept("B001", incoming_kg="200", current_kg="800"))
        self.assertFalse(registry.can_accept("B001", incoming_kg="201", current_kg="800"))

    def test_unknown_branch_cannot_accept(self) -> None:
        registry = CapacityRegistry()
        self.assertFalse(registry.can_accept("NOPE", incoming_kg="1", current_kg="0"))

    def test_negative_raises(self) -> None:
        registry = CapacityRegistry()
        with self.assertRaises(ValueError):
            registry.set_capacity(
                "B001",
                max_storage_kg="-1",
                max_orders_per_day=1,
                delivery_radius_km="1",
                workforce=1,
            )

    def test_total_storage(self) -> None:
        registry = CapacityRegistry()
        registry.set_capacity("B001", max_storage_kg="500", max_orders_per_day=1, delivery_radius_km="1", workforce=1)
        registry.set_capacity("B002", max_storage_kg="250", max_orders_per_day=1, delivery_radius_km="1", workforce=1)
        self.assertEqual(registry.total_storage_kg(), Decimal("750"))


if __name__ == "__main__":
    unittest.main()
