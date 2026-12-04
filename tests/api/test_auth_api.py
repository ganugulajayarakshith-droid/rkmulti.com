"""API endpoint tests for Day 3 auth: register/login/quick-login/roles.

Exercises the FastAPI handler functions directly against an in-memory SQLite
database (same hermetic pattern as the other ``tests/api`` suites).
"""

from __future__ import annotations

import os

os.environ.setdefault("JWT_SECRET_KEY", "test-secret-key")

import unittest

from fastapi import HTTPException
from sqlalchemy.orm import sessionmaker

import main as main_api
from core import database


def _session():
    engine = database.create_engine_from_url("sqlite://")
    database.init_schema(engine=engine)
    return sessionmaker(bind=engine)()


class AuthApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_register_links_customer_and_phone(self) -> None:
        result = main_api.register(
            main_api.RegisterRequest(
                username="alice", password="pw", name="Alice", phone="9111111111", email="alice@x.com"
            ),
            db=self.db,
        )
        self.assertEqual(result["user"]["roles"], ["customer"])
        self.assertEqual(result["user"]["phone"], "9111111111")
        self.assertEqual(result["user"]["customer_id"], result["customer"]["customer_id"])

    def test_login_by_username_email_and_phone(self) -> None:
        main_api.register(
            main_api.RegisterRequest(username="bob", password="pw", email="bob@x.com", phone="9222222222"),
            db=self.db,
        )
        for kwargs in ({"username": "bob"}, {"email": "bob@x.com"}, {"phone": "9222222222"}):
            result = main_api.login(main_api.LoginRequest(password="pw", **kwargs), db=self.db)
            self.assertEqual(result["user"]["username"], "bob")
            self.assertIn("access_token", result)
            self.assertIn("session_id", result)

    def test_login_wrong_password_rejected(self) -> None:
        main_api.register(main_api.RegisterRequest(username="bob", password="pw"), db=self.db)
        with self.assertRaises(HTTPException) as ctx:
            main_api.login(main_api.LoginRequest(username="bob", password="nope"), db=self.db)
        self.assertEqual(ctx.exception.status_code, 401)

    def test_quick_login_customer_and_kitchen(self) -> None:
        main_api._seed(self.db)
        customer = main_api.quick_login(main_api.QuickLoginRequest(role="customer"), db=self.db)
        self.assertIn("customer", customer["user"]["roles"])
        self.assertEqual(customer["user"]["username"], "demo")
        self.assertEqual(customer["user"]["customer_id"], "cust_demo")

        kitchen = main_api.quick_login(main_api.QuickLoginRequest(role="kitchen"), db=self.db)
        self.assertTrue({"vendor", "kitchen"}.issubset(set(kitchen["user"]["roles"])))

    def test_quick_login_invalid_role(self) -> None:
        main_api._seed(self.db)
        with self.assertRaises(HTTPException) as ctx:
            main_api.quick_login(main_api.QuickLoginRequest(role="admin"), db=self.db)
        self.assertEqual(ctx.exception.status_code, 400)

    def test_me_returns_roles_via_bearer(self) -> None:
        main_api.register(main_api.RegisterRequest(username="carol", password="pw"), db=self.db)
        login = main_api.login(main_api.LoginRequest(username="carol", password="pw"), db=self.db)
        me = main_api.me(authorization="Bearer " + login["access_token"], db=self.db)
        self.assertEqual(me["roles"], ["customer"])


if __name__ == "__main__":
    unittest.main()
