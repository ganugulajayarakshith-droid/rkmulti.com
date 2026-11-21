"""Tests for M01 Core Kernel — config_loader."""

from __future__ import annotations

import unittest
from decimal import Decimal

from core.config_loader import Config, ConfigError


class ConfigTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = Config.from_dict(
            {
                "db": {"host": "localhost", "port": 5432},
                "rate": "18.5",
                "flag": "true",
                "tags": [1, 2],
            }
        )

    def test_get_and_default(self) -> None:
        self.assertEqual(self.config.get("db.host"), "localhost")
        self.assertIsNone(self.config.get("missing"))
        self.assertEqual(self.config.get("missing", "d"), "d")

    def test_get_required(self) -> None:
        self.assertEqual(self.config.get_required("db.port"), 5432)
        with self.assertRaises(ConfigError):
            self.config.get_required("nope")

    def test_typed_getters(self) -> None:
        self.assertEqual(self.config.get_int("db.port"), 5432)
        self.assertEqual(self.config.get_decimal("rate"), Decimal("18.5"))
        self.assertTrue(self.config.get_bool("flag"))
        self.assertEqual(self.config.get_list("tags"), [1, 2])

    def test_invalid_int_raises(self) -> None:
        config = Config.from_dict({"x": "abc"})
        with self.assertRaises(ConfigError):
            config.get_int("x")

    def test_contains(self) -> None:
        self.assertIn("db.host", self.config)
        self.assertNotIn("db.nope", self.config)

    def test_to_dict(self) -> None:
        self.assertEqual(self.config.to_dict()["db"]["host"], "localhost")


if __name__ == "__main__":
    unittest.main()
