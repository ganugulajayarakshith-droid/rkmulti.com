"""Tests for M20 Delivery — pickup_request."""

from __future__ import annotations

import unittest

from modules.m20_delivery.pickup_request import PickupRequest


class PickupRequestTests(unittest.TestCase):
    def test_status(self) -> None:
        request = PickupRequest(None, "c1")
        request.set_status("scheduled")
        self.assertEqual(request.status, "scheduled")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            PickupRequest(None, "c1", status="nope")


if __name__ == "__main__":
    unittest.main()
