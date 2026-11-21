"""Tests for M57 Organization & Branch Engine — organization."""

from __future__ import annotations

import unittest

from modules.m02_business.company import Company
from modules.m57_organization.organization import Organization


class OrganizationTests(unittest.TestCase):
    def test_create_and_business_lines(self) -> None:
        org = Organization("ORG1", "Fresh Chain", business_lines=["veg", "fruits"])
        org.add_business_line("kirana")
        self.assertEqual(org.business_lines, ["veg", "fruits", "kirana"])

    def test_invalid_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            Organization("  ", "Fresh Chain")

    def test_invalid_currency_raises(self) -> None:
        with self.assertRaises(ValueError):
            Organization("ORG1", "Fresh Chain", currency="IN")

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            Organization("ORG1", "Fresh Chain", organization_type="unknown")

    def test_company_embedded(self) -> None:
        company = Company("Fresh Chain Pvt Ltd", cin="U12345AB2020PTC123456")
        org = Organization("ORG1", "Fresh Chain", company=company)
        self.assertTrue(org.is_multi_branch)
        self.assertEqual(org.to_dict()["company"]["legal_name"], "Fresh Chain Pvt Ltd")

    def test_remove_business_line(self) -> None:
        org = Organization("ORG1", "Fresh Chain", business_lines=["veg", "fruits"])
        self.assertTrue(org.remove_business_line("fruits"))
        self.assertFalse(org.remove_business_line("fruits"))


if __name__ == "__main__":
    unittest.main()
