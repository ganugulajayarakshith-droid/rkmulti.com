"""Tests for M57 Organization & Branch Engine — org_unit."""

from __future__ import annotations

import unittest

from modules.m02_business.branch import Branch
from modules.m57_organization.org_unit import OrgUnit


class OrgUnitTests(unittest.TestCase):
    def test_create_branch_unit(self) -> None:
        branch = Branch("B001", "Main", city="Hyderabad", pincode="500001")
        unit = OrgUnit("U1", "Main Branch", branch=branch, manager="Ravi")
        self.assertTrue(unit.is_branch)
        self.assertEqual(unit.branch_code, "B001")
        self.assertEqual(unit.manager, "Ravi")

    def test_business_lines(self) -> None:
        unit = OrgUnit("U1", "Main", business_lines=["veg"])
        unit.add_business_line("kirana")
        self.assertEqual(unit.business_lines, ["veg", "kirana"])

    def test_invalid_unit_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            OrgUnit("U1", "Main", unit_type="mystery")

    def test_invalid_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            OrgUnit("  ", "Main")

    def test_to_dict(self) -> None:
        data = OrgUnit("U1", "Main", parent_id="ROOT").to_dict()
        self.assertEqual(data["org_unit_id"], "U1")
        self.assertEqual(data["parent_id"], "ROOT")


if __name__ == "__main__":
    unittest.main()
