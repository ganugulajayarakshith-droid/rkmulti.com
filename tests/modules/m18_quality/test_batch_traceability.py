"""Tests for M18 Quality — batch_traceability."""

from __future__ import annotations

import unittest

from modules.m18_quality.batch_traceability import BatchTraceability


class BatchTraceabilityTests(unittest.TestCase):
    def test_trace(self) -> None:
        trace = BatchTraceability()
        trace.link("b1", "c1", "o1")
        trace.link("b1", "c2", "o2")
        self.assertEqual(len(trace.trace_batch("b1")), 2)
        self.assertEqual(trace.trace_customer("c1"), ["b1"])


if __name__ == "__main__":
    unittest.main()
