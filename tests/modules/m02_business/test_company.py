"""Tests for M02 Business Management — company."""

from __future__ import annotations

import unittest

from modules.m02_business.company import Company, validate_cin


class CompanyTests(unittest.TestCase):
    def test_validate_cin(self) -> None:
        self.assertTrue(validate_cin("U74999TG2016PTC104820"))
        self.assertFalse(validate_cin("invalid"))

    def test_registered_company(self) -> None:
        company = Company("Rathna Krishna Farms Pvt Ltd", cin="U74999TG2016PTC104820")
        self.assertTrue(company.is_registered)

    def test_unregistered_company(self) -> None:
        company = Company("Sole Proprietor")
        self.assertFalse(company.is_registered)

    def test_invalid_cin_raises(self) -> None:
        with self.assertRaises(ValueError):
            Company("X", cin="123")

    def test_invalid_entity_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            Company("X", entity_type="nope")

    def test_to_dict(self) -> None:
        company = Company("X", cin="U74999TG2016PTC104820")
        self.assertEqual(company.to_dict()["cin"], "U74999TG2016PTC104820")


if __name__ == "__main__":
    unittest.main()
