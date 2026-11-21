"""M01 Core Kernel — database.

Purpose
-------
SQLAlchemy connection layer for the platform. Reads ``DATABASE_URL`` from
``.env`` (Supabase PostgreSQL by default) and exposes a shared declarative
``Base``, a lazily-created ``Engine`` and ``sessionmaker``, a FastAPI
``get_db`` dependency, and schema bootstrap / connection-check helpers.

Boundary
--------
* Infra only. No business logic.
* Never connects at import time — engines are created lazily so the app can
  boot even before credentials are configured.
* Supports a test/dev override via the ``DATABASE_URL`` environment variable
  (e.g. a local PostgreSQL or a SQLite file for offline schema checks).

Code → tests/core/test_database.py · 🔒 locked (M01).
"""

from __future__ import annotations

import logging
import os
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional

from sqlalchemy import create_engine, inspect, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

logger = logging.getLogger("commerce_platform.database")

# ---------------------------------------------------------------------------
# .env loading (dotenv when available, tiny manual fallback otherwise)
# ---------------------------------------------------------------------------
try:  # pragma: no cover - optional dependency
    from dotenv import load_dotenv as _dotenv_load

    _HAS_DOTENV = True
except Exception:  # pragma: no cover - fallback path
    _HAS_DOTENV = False

_PROJECT_ROOT = Path(__file__).resolve().parents[1]  # commerce_platform/
_ENV_PATH = _PROJECT_ROOT / ".env"

# Markers that tell us DATABASE_URL is still a template, not real credentials.
_PLACEHOLDER_MARKERS = (
    "[your-password]",
    "your-password",
    "<password>",
    "changeme",
    "change-me",
    "password>",
)

# Stable error-code namespace for this module.
ERR_NO_URL = "DB-0001"
ERR_BAD_ENGINE = "DB-0002"


class DatabaseError(RuntimeError):
    """Raised for fatal database configuration problems."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


def load_env(path: Optional[Path] = None) -> Path:
    """Load ``.env`` into ``os.environ`` (never overwrites existing vars)."""
    env_path = path or _ENV_PATH
    if _HAS_DOTENV:
        _dotenv_load(dotenv_path=env_path, override=False)
    # Manual fallback keeps this module dependency-light and also covers the
    # case where dotenv is present but the file uses unusual quoting.
    if env_path.exists():
        for raw in env_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            if key and key not in os.environ:
                os.environ[key] = value.strip().strip('"').strip("'")
    return env_path


def resolve_database_url() -> str:
    """Return the resolved ``DATABASE_URL`` (from env or ``.env``)."""
    load_env()
    url = os.environ.get("DATABASE_URL", "").strip()
    if not url:
        raise DatabaseError(
            ERR_NO_URL,
            "DATABASE_URL is not set in .env or the environment",
        )
    return url


def is_placeholder_url(url: Optional[str] = None) -> bool:
    """True when ``url`` still contains a template/placeholder credential."""
    value = (url or os.environ.get("DATABASE_URL", "")).lower()
    return any(marker in value for marker in _PLACEHOLDER_MARKERS)


# ---------------------------------------------------------------------------
# Engine / session factory (lazy)
# ---------------------------------------------------------------------------
_engine: Optional[Engine] = None
_session_factory: Optional[sessionmaker] = None

# Shared declarative base. ORM models in ``core.models`` subclass this.
Base = declarative_base()


def create_engine_from_url(url: str, **kwargs: Any) -> Engine:
    """Build an Engine with sane defaults for the given SQLAlchemy URL."""
    if not url:
        raise DatabaseError(ERR_BAD_ENGINE, "database URL cannot be empty")
    # SQLAlchemy 2.1 defaults a bare ``postgresql://`` scheme to the psycopg
    # (v3) driver; this project pins psycopg2-binary, so force psycopg2.
    if url.startswith("postgresql://"):
        url = "postgresql+psycopg2://" + url[len("postgresql://") :]
    options: Dict[str, Any] = {"pool_pre_ping": True}
    if url.startswith("postgresql"):
        # Fail fast (5s) instead of hanging when the Supabase host is
        # unreachable or credentials are still placeholders.
        options.setdefault("connect_args", {"connect_timeout": 5})
    if url.startswith("sqlite"):
        # Allow a single in-memory SQLite DB to be shared across threads
        # (used by the schema-verification test).
        options.setdefault("connect_args", {"check_same_thread": False})
        if url in ("sqlite://", "sqlite:///:memory:"):
            from sqlalchemy.pool import StaticPool

            options["poolclass"] = StaticPool
    options.update(kwargs)
    return create_engine(url, **options)


def get_engine() -> Engine:
    """Return the process-wide Engine, creating it on first use."""
    global _engine
    if _engine is None:
        _engine = create_engine_from_url(resolve_database_url())
    return _engine


def get_session_factory() -> sessionmaker:
    """Return the process-wide ``sessionmaker``, creating it on first use."""
    global _session_factory
    if _session_factory is None:
        _session_factory = sessionmaker(
            bind=get_engine(),
            autoflush=False,
            autocommit=False,
            expire_on_commit=False,
        )
    return _session_factory


def get_db() -> Iterator[Session]:
    """FastAPI dependency: yield a scoped session and always close it."""
    db = get_session_factory()()
    try:
        yield db
    finally:
        db.close()



# ---------------------------------------------------------------------------
# Schema bootstrap + verification
# ---------------------------------------------------------------------------
def _ensure_models_imported() -> None:
    """Import ``core.models`` so every ORM class registers on ``Base``."""
    from core import models  # noqa: F401  (side effect: register tables)


def init_db(*, engine: Optional[Engine] = None) -> Engine:
    """Create all registered tables and return the engine used."""
    _ensure_models_imported()
    target = engine or get_engine()
    Base.metadata.create_all(bind=target)
    return target


def table_names(*, engine: Optional[Engine] = None) -> List[str]:
    """Return the sorted list of registered schema table names."""
    _ensure_models_imported()
    return sorted(Base.metadata.tables.keys())


def init_schema(*, engine: Optional[Engine] = None) -> Dict[str, Any]:
    """Create every table and return a per-table zero-error report.

    This is the canonical "confirm schema tables initialize with zero errors"
    check: it creates the full schema, re-reads the live table list from the
    database, and reports any table that failed to appear.
    """
    _ensure_models_imported()
    target = engine or get_engine()
    report: Dict[str, Any] = {"engine": str(target.url), "tables": {}, "errors": 0}

    create_errors: List[str] = []
    try:
        Base.metadata.create_all(bind=target)
    except Exception as exc:  # pragma: no cover - DB-level failure
        create_errors.append(f"{type(exc).__name__}: {exc}")

    try:
        live = set(inspect(target).get_table_names())
    except Exception as exc:  # pragma: no cover - can't inspect
        live = set()
        create_errors.append(f"inspect failed: {type(exc).__name__}: {exc}")

    for name in sorted(Base.metadata.tables.keys()):
        ok = name in live
        report["tables"][name] = {"created": ok, "error": None if ok else "missing"}
        if not ok:
            report["errors"] += 1

    report["create_errors"] = create_errors
    if create_errors:
        report["errors"] += len(create_errors)
    return report


def check_connection(*, engine: Optional[Engine] = None) -> Dict[str, Any]:
    """Verify connection stability with a lightweight ``SELECT 1``."""
    result: Dict[str, Any] = {
        "connected": False,
        "url": "",
        "placeholder": False,
        "errors": [],
    }
    try:
        target = engine or get_engine()
        result["url"] = str(target.url)
        result["placeholder"] = is_placeholder_url(str(target.url))
    except Exception as exc:  # noqa: BLE001 - engine creation failure
        result["errors"].append(f"{type(exc).__name__}: {exc}")
        return result

    try:
        with target.connect() as conn:
            conn.execute(text("SELECT 1"))
        result["connected"] = True
    except Exception as exc:  # noqa: BLE001 - report, don't raise
        result["errors"].append(f"{type(exc).__name__}: {exc}")
    return result


def reset() -> None:
    """Drop cached engine/session (mainly for tests)."""
    global _engine, _session_factory
    if _engine is not None:
        _engine.dispose()
    _engine = None
    _session_factory = None
