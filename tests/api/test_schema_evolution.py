"""Tests for existing-table schema evolution + ``/orders`` for the demo customer.

Reproduces the Railway scenario where an older ``orders`` table already exists
without newer columns (``payment_method`` / ``payment_status`` /
``payment_reference`` / ``restaurant_id``). ``init_schema`` must add the missing
columns idempotently so ``GET /orders?customer_id=cust_demo`` returns 200 instead
of raising a SQLAlchemy ``ProgrammingError``.
"""

from __future__ import annotations

import os

os.environ.setdefault("JWT_SECRET_KEY", "test-secret-key")

import unittest

from sqlalchemy import inspect, text
from sqlalchemy.orm import sessionmaker

import main as main_api
from core import database


def _legacy_orders_ddl() -> str:
    """DDL for an ``orders`` table from an older deployment (no newer columns)."""
    return (
        "CREATE TABLE orders ("
        "order_id VARCHAR(64) PRIMARY KEY, "
        "customer_id VARCHAR(64) NOT NULL, "
        "status VARCHAR(32) NOT NULL, "
        "business_line VARCHAR(32), "
        "created_at FLOAT NOT NULL DEFAULT 0.0"
        ")"
    )


NEW_ORDER_COLUMNS = ("payment_method", "payment_status", "payment_reference", "restaurant_id")


class SchemaEvolutionTests(unittest.TestCase):
    def test_init_schema_adds_missing_columns_idempotently(self) -> None:
        engine = database.create_engine_from_url("sqlite://")
        with engine.begin() as conn:
            conn.execute(text(_legacy_orders_ddl()))

        report = database.init_schema(engine=engine)

        self.assertEqual(report["errors"], 0, report)
        for col in NEW_ORDER_COLUMNS:
            self.assertIn(f"orders.{col}", report["columns_added"])

        live = {c["name"] for c in inspect(engine).get_columns("orders")}
        for col in NEW_ORDER_COLUMNS:
            self.assertIn(col, live)

        # A second run is a no-op (idempotent) and still error-free.
        second = database.init_schema(engine=engine)
        self.assertEqual(second["errors"], 0, second)
        self.assertEqual(second["columns_added"], [])


class OrdersEndpointEvolutionTests(unittest.TestCase):
    def test_list_orders_for_cust_demo_returns_200(self) -> None:
        engine = database.create_engine_from_url("sqlite://")
        with engine.begin() as conn:
            conn.execute(text(_legacy_orders_ddl()))

        database.init_schema(engine=engine)

        db = sessionmaker(bind=engine)()
        try:
            summary = main_api._seed(db)
            self.assertEqual(summary["orders"], 2)

            result = main_api.list_orders(customer_id="cust_demo", db=db)
            self.assertEqual(result["count"], 2)
            self.assertEqual({o["customer_id"] for o in result["items"]}, {"cust_demo"})
        finally:
            db.close()


if __name__ == "__main__":
    unittest.main()
