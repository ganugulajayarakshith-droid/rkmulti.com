"""Tests for M29 Telephony Integration — ivr_menu."""

from __future__ import annotations

import unittest

from modules.m29_telephony.ivr_menu import IvrMenu


class IvrMenuTests(unittest.TestCase):
    def test_route(self) -> None:
        menu = IvrMenu("m1", "Main Menu", greeting="Welcome")
        menu.add_option("1", "sales")
        menu.add_option("2", "support")
        self.assertEqual(menu.route("1"), "sales")
        self.assertIsNone(menu.route("9"))

    def test_empty_raises(self) -> None:
        menu = IvrMenu("m1", "Main")
        with self.assertRaises(ValueError):
            menu.add_option("", "sales")


if __name__ == "__main__":
    unittest.main()
