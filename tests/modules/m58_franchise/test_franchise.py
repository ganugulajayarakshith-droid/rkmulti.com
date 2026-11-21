"""Tests for M58 Franchise Management — franchise."""

from __future__ import annotations

import unittest

from modules.m02_business.company import Company
from modules.m58_franchise.franchise import Franchise


class FranchiseTests(unittest.TestCase):
    def test_create_and_business_lines(self) -> None:
        franchise = Franchise("F1", "West Franchise", business_lines=["veg", "kirana"])
        self.assertEqual(franchise.business_lines, ["veg", "kirana"])
        self.assertTrue(franchise.is_multi_line)

    def test_invalid_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            Franchise("  ", "West Franchise")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            Franchise("F1", "West Franchise", status="unknown")

    def test_company_embedded(self) -> None:
        company = Company("West Franchise Pvt Ltd", cin="U12345TG2020PTC654321")
        franchise = Franchise("F1", "West Franchise", company=company)
        self.assertEqual(franchise.to_dict()["company"]["cin"], "U12345TG2020PTC654321")

    def test_since_date(self) -> None:
        franchise = Franchise("F1", "West Franchise", since="2024-01-15")
        self.assertEqual(franchise.since.isoformat(), "2024-01-15")

    def test_remove_business_line(self) -> None:
        franchise = Franchise("F1", "West Franchise", business_lines=["veg", "fruits"])
        self.assertTrue(franchise.remove_business_line("fruits"))
        self.assertFalse(franchise.remove_business_line("fruits"))


if __name__ == "__main__":
    unittest.main()
