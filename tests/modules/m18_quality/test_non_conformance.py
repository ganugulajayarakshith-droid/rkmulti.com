"""Tests for M18 Quality — non_conformance."""

from __future__ import annotations

import unittest

from modules.m18_quality.non_conformance import NonConformance


class NonConformanceTests(unittest.TestCase):
    def test_resolve(self) -> None:
        nc = NonConformance("nc1", "TDS above limit", severity="major")
        nc.resolve()
        self.assertEqual(nc.status, "resolved")

    def test_invalid_severity_raises(self) -> None:
        with self.assertRaises(ValueError):
            NonConformance("nc1", "x", severity="nope")


if __name__ == "__main__":
    unittest.main()
