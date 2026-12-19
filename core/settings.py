"""Production configuration / settings.

Purpose
-------
Single source of truth for runtime configuration read from ``.env`` (loaded via
``core.database.load_env``). Groups the keys required for a production
deployment into three areas:

* Supabase PostgreSQL  -> ``DATABASE_URL``
* JWT security         -> ``JWT_SECRET_KEY`` / ``JWT_ALGORITHM`` /
                          ``JWT_ACCESS_TOKEN_EXPIRE_MINUTES``
* API endpoints        -> ``API_V1_PREFIX`` / ``APP_ENV`` / ``APP_HOST`` /
                          ``APP_PORT`` / ``CORS_ORIGINS``

Boundary
--------
* Pure configuration. No business logic and no I/O beyond reading environment
  variables (``.env`` is loaded once through ``core.database.load_env``).

Code → tests/core/test_settings.py (Phase 4).
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from typing import List, Optional

from core.database import load_env


class SettingsError(RuntimeError):
    """Raised for invalid configuration values."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


def _redact_url(url: str) -> str:
    """Mask the password portion of a SQLAlchemy URL."""
    return re.sub(r"(://[^:/@]+:)[^@]*(@)", r"\1****\2", url or "")


def _to_int(value: Optional[str], default: int) -> int:
    if value is None or not value.strip():
        return default
    try:
        return int(value.strip())
    except ValueError as exc:
        raise SettingsError("CFG-0101", f"expected an int, got {value!r}") from exc


def _to_list(value: Optional[str], default: List[str]) -> List[str]:
    if value is None or not value.strip():
        return list(default)
    return [item.strip() for item in value.split(",") if item.strip()]


@dataclass(frozen=True)
class Settings:
    database_url: str
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 60
    api_v1_prefix: str = "/api/v1"
    app_name: str = "AI Personal Commerce Platform"
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    cors_origins: List[str] = field(default_factory=lambda: ["*"])
    database_echo: bool = False
    razorpay_key_id: str = ""
    razorpay_key_secret: str = ""

    def missing_required_keys(self) -> List[str]:
        """Return the required configuration keys that are unset/empty."""
        missing: List[str] = []
        if not self.database_url:
            missing.append("DATABASE_URL")
        if not self.jwt_secret_key:
            missing.append("JWT_SECRET_KEY")
        return missing

    def is_production(self) -> bool:
        return self.app_env.strip().lower() in {"prod", "production"}

    def redacted(self) -> dict:
        """Return a human-safe dict with secrets masked (for logs)."""
        return {
            "database_url": _redact_url(self.database_url),
            "jwt_secret_key": "***" if self.jwt_secret_key else "",
            "jwt_algorithm": self.jwt_algorithm,
            "jwt_access_token_expire_minutes": self.jwt_access_token_expire_minutes,
            "api_v1_prefix": self.api_v1_prefix,
            "app_name": self.app_name,
            "app_env": self.app_env,
            "app_host": self.app_host,
            "app_port": self.app_port,
            "cors_origins": self.cors_origins,
            "database_echo": self.database_echo,
            "razorpay_key_id": self.razorpay_key_id or "",
            "razorpay_key_secret": "***" if self.razorpay_key_secret else "",
        }


def get_settings() -> Settings:
    """Build a ``Settings`` object from the environment (``.env`` included)."""
    load_env()
    env = os.environ
    return Settings(
        database_url=env.get("DATABASE_URL", "").strip(),
        jwt_secret_key=env.get("JWT_SECRET_KEY", "").strip(),
        jwt_algorithm=env.get("JWT_ALGORITHM", "HS256").strip() or "HS256",
        jwt_access_token_expire_minutes=_to_int(
            env.get("JWT_ACCESS_TOKEN_EXPIRE_MINUTES"), 60
        ),
        api_v1_prefix=env.get("API_V1_PREFIX", "/api/v1").strip() or "/api/v1",
        app_name=env.get("APP_NAME", "AI Personal Commerce Platform").strip()
        or "AI Personal Commerce Platform",
        app_env=env.get("APP_ENV", "development").strip() or "development",
        app_host=env.get("APP_HOST", "0.0.0.0").strip() or "0.0.0.0",
        app_port=_to_int(env.get("APP_PORT"), 8000),
        cors_origins=_to_list(env.get("CORS_ORIGINS"), ["*"]),
        database_echo=env.get("DATABASE_ECHO", "false").strip().lower()
        in {"1", "true", "yes", "on"},
        razorpay_key_id=env.get("RAZORPAY_KEY_ID", "").strip(),
        razorpay_key_secret=env.get("RAZORPAY_KEY_SECRET", "").strip(),
    )


_settings_cache: Optional[Settings] = None


def settings() -> Settings:
    """Return the cached, process-wide ``Settings`` (created on first use)."""
    global _settings_cache
    if _settings_cache is None:
        _settings_cache = get_settings()
    return _settings_cache


def reset_settings() -> None:
    """Clear the cached settings (mainly for tests)."""
    global _settings_cache
    _settings_cache = None
