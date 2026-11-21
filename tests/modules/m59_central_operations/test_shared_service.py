"""Tests for M59 Central Operations — shared_service."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m59_central_operations.shared_service import SharedService


class SharedServiceTests(unittest.TestCase):
    def test_equal_allocation(self) -> None:
        service = SharedService("SS1", "Marketing", cost="100")
        service.allocate(["B001", "B002"])
        self.assertEqual(service.allocation_for("B001"), Decimal("50.00"))
        self.assertEqual(service.total_allocated(), Decimal("100.00"))
        self.assertEqual(service.unallocated(), Decimal("0"))

    def test_equal_allocation_rounding(self) -> None:
        service = SharedService("SS1", "Marketing", cost="100")
        service.allocate(["B001", "B002", "B003"])
        self.assertEqual(service.total_allocated(), Decimal("100.00"))

    def test_weighted_allocation(self) -> None:
        service = SharedService("SS1", "Marketing", cost="100", basis="weighted")
        service.allocate(["B001", "B002"], weights={"B001": "1", "B002": "3"})
        self.assertEqual(service.allocation_for("B001"), Decimal("25.00"))
        self.assertEqual(service.allocation_for("B002"), Decimal("75.00"))

    def test_weighted_requires_weights(self) -> None:
        service = SharedService("SS1", "Marketing", cost="100", basis="weighted")
        with self.assertRaises(ValueError):
            service.allocate(["B001", "B002"])

    def test_empty_branches_raises(self) -> None:
        service = SharedService("SS1", "Marketing", cost="100")
        with self.assertRaises(ValueError):
            service.allocate([])

    def test_negative_cost_raises(self) -> None:
        with self.assertRaises(ValueError):
            SharedService("SS1", "Marketing", cost="-1")


if __name__ == "__main__":
    unittest.main()
