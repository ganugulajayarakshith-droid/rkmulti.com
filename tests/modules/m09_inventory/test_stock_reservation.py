"""Tests for M09 Inventory — stock_reservation."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.inventory_manager import InventoryManager
from modules.m09_inventory.stock_reservation import StockReservation


class StockReservationTests(unittest.TestCase):
    def test_reserve_and_reserved(self) -> None:
        reservation = StockReservation()
        self.assertTrue(reservation.reserve("p1", "5", "ref1"))
        self.assertEqual(reservation.reserved("p1"), Decimal("5"))

    def test_release(self) -> None:
        reservation = StockReservation()
        reservation.reserve("p1", "5", "ref1")
        reservation.reserve("p2", "3", "ref1")
        self.assertEqual(reservation.release("ref1"), Decimal("8"))
        self.assertEqual(reservation.reserved("p1"), Decimal("0"))

    def test_reserve_checks_inventory(self) -> None:
        inv = InventoryManager()
        inv.set_stock("p1", "10")
        reservation = StockReservation(inv)
        self.assertTrue(reservation.reserve("p1", "5", "r1"))
        self.assertFalse(reservation.reserve("p1", "6", "r2"))

    def test_non_positive_raises(self) -> None:
        reservation = StockReservation()
        with self.assertRaises(ValueError):
            reservation.reserve("p1", "0", "r1")


if __name__ == "__main__":
    unittest.main()
