"""Tests for M24 Vehicle — vehicle_document."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m24_vehicle.vehicle_document import VehicleDocument


class VehicleDocumentTests(unittest.TestCase):
    def test_expiry(self) -> None:
        doc = VehicleDocument("d1", "v1", "insurance", expiry_date="2026-12-31")
        self.assertTrue(doc.is_expired(dt.date(2027, 1, 1)))
        self.assertFalse(doc.is_expired(dt.date(2026, 12, 1)))

    def test_no_expiry(self) -> None:
        self.assertFalse(VehicleDocument("d1", "v1", "rc").is_expired())


if __name__ == "__main__":
    unittest.main()
