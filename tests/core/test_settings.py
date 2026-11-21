"""Tests for M01 Core Kernel — settings (Phase 4)."""

from __future__ import annotations

import unittest

from core.settings import Settings


class SettingsTests(unittest.TestCase):
    def test_missing_required_keys(self) -> None:
        settings = Settings(database_url="", jwt_secret_key="")
        self.assertEqual(settings.missing_required_keys(), ["DATABASE_URL", "JWT_SECRET_KEY"])

    def test_no_missing_when_configured(self) -> None:
        settings = Settings(database_url="postgresql://u:p@h/db", jwt_secret_key="k")
        self.assertEqual(settings.missing_required_keys(), [])

    def test_is_production(self) -> None:
        self.assertFalse(Settings(database_url="d", jwt_secret_key="k").is_production())
        self.assertTrue(
            Settings(database_url="d", jwt_secret_key="k", app_env="production").is_production()
        )

    def test_redacted_hides_secrets(self) -> None:
        settings = Settings(database_url="postgresql://u:secret@h:5432/db", jwt_secret_key="k")
        self.assertNotIn("secret", settings.redacted()["database_url"])
        self.assertEqual(settings.redacted()["jwt_secret_key"], "***")

    def test_defaults(self) -> None:
        settings = Settings(database_url="d", jwt_secret_key="k")
        self.assertEqual(settings.api_v1_prefix, "/api/v1")
        self.assertEqual(settings.jwt_algorithm, "HS256")
        self.assertEqual(settings.jwt_access_token_expire_minutes, 60)
        self.assertEqual(settings.cors_origins, ["*"])


if __name__ == "__main__":
    unittest.main()
