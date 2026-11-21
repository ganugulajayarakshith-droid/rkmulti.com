#!/usr/bin/env python
"""Verify Supabase PostgreSQL connection stability and schema initialization.

Usage (from the ``commerce_platform`` directory)::

    python scripts/verify_database.py            # use DATABASE_URL from .env
    python scripts/verify_database.py --sqlite   # offline schema check (no creds)

Exit code is 0 when every registered schema table initializes with zero errors.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]  # commerce_platform/
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from core import database  # noqa: E402
from core.database import (  # noqa: E402
    check_connection,
    create_engine_from_url,
    init_schema,
    is_placeholder_url,
    resolve_database_url,
    table_names,
)


def _redact(url: str) -> str:
    """Mask the password portion of a SQLAlchemy URL (robust to brackets)."""
    return re.sub(r"(://[^:/@]+:)[^@]*(@)", r"\1****\2", url)


def _print_report(report: dict) -> int:
    print(f"engine : {_redact(report['engine'])}")
    print(f"errors : {report['errors']}")
    for name in sorted(report["tables"]):
        info = report["tables"][name]
        status = "OK" if info["created"] else f"FAILED {info['error']}"
        print(f"  {name:20s} {status}")
    for err in report.get("create_errors", []):
        print(f"  create_error: {err}")
    return report["errors"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sqlite",
        action="store_true",
        help="verify schema against an in-memory SQLite DB (no credentials needed)",
    )
    args = parser.parse_args()

    if args.sqlite:
        engine = create_engine_from_url("sqlite://")
        print("offline schema verification (SQLite in-memory)")
        report = init_schema(engine=engine)
        errors = _print_report(report)
        print(f"\nregistered tables: {len(table_names())}")
        return 0 if errors == 0 else 1

    url = resolve_database_url()
    print(f"database: {_redact(url)}")
    print(f"placeholder credential: {is_placeholder_url(url)}")

    conn = check_connection()
    print(f"connection stable: {conn['connected']}")
    for err in conn["errors"]:
        print(f"  error: {err}")

    if not conn["connected"]:
        print("\nWARNING: could not reach the database, so live schema creation was skipped.")
        print("Run with --sqlite to confirm the schema DDL initializes with zero errors.")
        return 1

    report = init_schema()
    errors = _print_report(report)
    print(f"\nregistered tables: {len(table_names())}")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
