"""Tests for M52 Support — consent."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m52_support.consent import Consent


class ConsentTests(unittest.TestCase):
    def test_grant_active(self) -> None:
        consent = Consent("c1", "location")
        consent.grant()
        self.assertTrue(consent.is_active(dt.date(2024, 1, 1)))

    def test_revoke(self) -> None:
        consent = Consent("c1", "location", granted=True)
        consent.revoke()
        self.assertFalse(consent.is_active(dt.date(2024, 1, 1)))

    def test_expired(self) -> None:
        consent = Consent("c1", "location", granted=True, expiry=dt.date(2024, 1, 1))
        self.assertFalse(consent.is_active(dt.date(2024, 1, 2)))


if __name__ == "__main__":
    unittest.main()
