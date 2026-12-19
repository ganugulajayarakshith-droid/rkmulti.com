"""Tests for M01 Core Kernel — database (Supabase PostgreSQL integration)."""

from __future__ import annotations

import unittest

from sqlalchemy.orm import sessionmaker

from core import database
from core import repositories as repos
from modules.m04_customer.customer import Customer
from modules.m05_catalog.product import Product


EXPECTED_TABLES = {
    "analytics_entries",
    "b2b_enquiries",
    "bills",
    "branch_metrics",
    "cart_items",
    "carts",
    "compliance_controls",
    "compliance_results",
    "customer_addresses",
    "customers",
    "delivery_zones",
    "franchise_ledger_entries",
    "franchise_settlements",
    "franchises",
    "governance_audit_logs",
    "governance_policies",
    "invoice_items",
    "kitchen_orders",
    "menu_items",
    "order_items",
    "orders",
    "payments",
    "products",
    "restaurants",
    "service_areas",
    "user_sessions",
    "users",
    "weighing_records",
    "weighings",
}


class DatabaseSchemaTests(unittest.TestCase):
    def setUp(self) -> None:
        # Hermetic in-memory SQLite engine (no live Supabase credentials needed).
        self.engine = database.create_engine_from_url("sqlite://")
        self.report = database.init_schema(engine=self.engine)

    def test_schema_initializes_with_zero_errors(self) -> None:
        self.assertEqual(self.report["errors"], 0, self.report)
        self.assertEqual(self.report["create_errors"], [])

    def test_all_registered_tables_created(self) -> None:
        self.assertEqual(set(database.table_names()), EXPECTED_TABLES)
        for name in EXPECTED_TABLES:
            self.assertTrue(self.report["tables"][name]["created"], name)

    def test_connection_check_succeeds(self) -> None:
        result = database.check_connection(engine=self.engine)
        self.assertTrue(result["connected"], result)


class RepositoryRoundTripTests(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = database.create_engine_from_url("sqlite://")
        database.init_schema(engine=self.engine)
        self.session = sessionmaker(bind=self.engine)()

    def tearDown(self) -> None:
        self.session.close()

    def test_customer_and_product_round_trip(self) -> None:
        customers = repos.CustomerRepository(self.session)
        customers.add(Customer("c1", "Ravi", phone="111", segment="household"))
        self.assertEqual(customers.get("c1").name, "Ravi")
        self.assertEqual(customers.find_by_phone("111").customer_id, "c1")

        products = repos.ProductRepository(self.session)
        products.add(Product("p1", "Tomato", sku="SKU-1", business_line="veg"))
        self.assertEqual(products.find_by_sku("SKU-1").product_id, "p1")
        self.assertEqual(len(products.find_by_business_line("veg")), 1)

    def test_user_round_trip(self) -> None:
        from modules.m03_identity.user import User

        users = repos.UserRepository(self.session)
        users.add(User("u1", "alice", hashed_password="x", roles=["customer"]))
        self.assertEqual(users.find_by_username("alice").user_id, "u1")


if __name__ == "__main__":
    unittest.main()
