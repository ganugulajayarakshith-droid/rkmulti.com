"""Tests for M08 Supplier / Procurement — vendor_performance."""

from __future__ import annotations

import unittest

from modules.m08_supplier.vendor_performance import VendorPerformance


class VendorPerformanceTests(unittest.TestCase):
    def test_empty(self) -> None:
        perf = VendorPerformance("s1")
        self.assertEqual(perf.deliveries, 0)
        self.assertEqual(perf.on_time_rate(), 0.0)

    def test_rates_and_score(self) -> None:
        perf = VendorPerformance("s1")
        perf.record_delivery(on_time=True, quality_ok=True)
        perf.record_delivery(on_time=False, quality_ok=True)
        self.assertEqual(perf.deliveries, 2)
        self.assertEqual(perf.on_time_rate(), 0.5)
        self.assertEqual(perf.quality_rate(), 1.0)
        self.assertEqual(perf.score(), 0.75)

    def test_invalid_supplier_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            VendorPerformance("  ")


if __name__ == "__main__":
    unittest.main()
