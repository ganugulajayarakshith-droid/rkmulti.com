"""Tests for M02 Business Management — branch."""

from __future__ import annotations

import unittest

from modules.m02_business.branch import Branch


class BranchTests(unittest.TestCase):
    def test_create_and_full_address(self) -> None:
        branch = Branch("B001", "Main", city="Hyderabad", state="Telangana", pincode="500001")
        self.assertEqual(branch.full_address, "Hyderabad, Telangana, 500001")

    def test_business_lines(self) -> None:
        branch = Branch("B001", "Main", business_lines=["veg"])
        branch.add_business_line("kirana")
        self.assertEqual(branch.business_lines, ["veg", "kirana"])

    def test_invalid_pincode_raises(self) -> None:
        with self.assertRaises(ValueError):
            Branch("B001", "Main", pincode="123")

    def test_invalid_branch_code_raises(self) -> None:
        with self.assertRaises(ValueError):
            Branch("  ", "Main")

    def test_remove_business_line(self) -> None:
        branch = Branch("B001", "Main", business_lines=["veg", "fruits"])
        self.assertTrue(branch.remove_business_line("fruits"))
        self.assertFalse(branch.remove_business_line("fruits"))

    def test_to_dict(self) -> None:
        data = Branch("B001", "Main", pincode="500001").to_dict()
        self.assertEqual(data["pincode"], "500001")


if __name__ == "__main__":
    unittest.main()
