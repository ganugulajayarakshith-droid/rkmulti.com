"""Tests for M02 Business Management — gst_profile."""

from __future__ import annotations

import unittest

from modules.m02_business.gst_profile import GstProfile, gstin_check_digit, validate_gstin


class GstProfileTests(unittest.TestCase):
    def test_check_digit_roundtrip(self) -> None:
        prefix = "27AAPFU0939F1Z"
        check = gstin_check_digit(prefix)
        self.assertTrue(validate_gstin(prefix + check))

    def test_invalid_gstin(self) -> None:
        self.assertFalse(validate_gstin("invalid"))

    def test_create_profile(self) -> None:
        prefix = "27AAPFU0939F1Z"
        gstin = prefix + gstin_check_digit(prefix)
        profile = GstProfile(gstin)
        self.assertEqual(profile.state_code, "27")
        self.assertEqual(profile.pan, "AAPFU0939F")

    def test_invalid_gstin_raises(self) -> None:
        with self.assertRaises(ValueError):
            GstProfile("INVALIDGSTINXX")

    def test_is_composition(self) -> None:
        prefix = "27AAPFU0939F1Z"
        gstin = prefix + gstin_check_digit(prefix)
        self.assertFalse(GstProfile(gstin).is_composition)
        self.assertTrue(GstProfile(gstin, registration_type="composition").is_composition)

    def test_to_dict_has_decimal_strings(self) -> None:
        prefix = "27AAPFU0939F1Z"
        gstin = prefix + gstin_check_digit(prefix)
        data = GstProfile(gstin).to_dict()
        self.assertEqual(data["cgst_rate"], "9")


if __name__ == "__main__":
    unittest.main()
