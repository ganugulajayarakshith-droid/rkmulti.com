"""Tests for M18 Quality — quality_standard."""

from __future__ import annotations

import unittest

from modules.m18_quality.quality_standard import QualityStandard


class QualityStandardTests(unittest.TestCase):
    def test_parameters(self) -> None:
        standard = QualityStandard("qs1", "Water BIS", parameters={"tds": "50"})
        standard.add_parameter("ph", "7")
        self.assertEqual(standard.get_parameter("tds"), "50")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            QualityStandard("qs1", "  ")


if __name__ == "__main__":
    unittest.main()
