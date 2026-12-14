"""API endpoint tests for Day 3 payment modes (COD/UPI) + order history."""

from __future__ import annotations

import os

os.environ.setdefault("JWT_SECRET_KEY", "test-secret-key")

import unittest

from fastapi import HTTPException
from sqlalchemy.orm import sessionmaker

import main as main_api
from core import database
from core import models as m


def _session():
    engine = database.create_engine_from_url("sqlite://")
    database.init_schema(engine=engine)
    return sessionmaker(bind=engine)()


def _place(db, *, method="cod", customer_id="cust_1", name="Dosa"):
    return main_api.place_order(
        main_api.OrderPlaceRequest(
            customer_id=customer_id,
            items=[main_api.CartItemRequest(product_id="m1", quantity="2", rate="99", name=name)],
            payment_method=method,
            restaurant_id="r1",
        ),
        db=db,
    )


class PaymentApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_cod_order_persists_payment(self) -> None:
        order = _place(self.db, method="cod")
        self.assertEqual(order["payment_method"], "cod")
        self.assertEqual(order["payment_status"], "pending")
        self.assertIsNone(order["payment_reference"])
        self.assertEqual(order["total"], "198.00")
        self.assertEqual(order["items"][0]["name"], "Dosa")

    def test_upi_order_generates_reference(self) -> None:
        order = _place(self.db, method="upi")
        self.assertEqual(order["payment_method"], "upi")
        self.assertEqual(order["payment_status"], "pending")
        self.assertTrue(order["payment_reference"].startswith("UPI-"))

    def test_invalid_payment_method_rejected(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            _place(self.db, method="bitcoin")
        self.assertEqual(ctx.exception.status_code, 400)

    def test_payment_status_update(self) -> None:
        order = _place(self.db, method="upi")
        updated = main_api.update_payment_status(
            order["order_id"], main_api.PaymentStatusRequest(status="success"), db=self.db
        )
        self.assertEqual(updated["payment_status"], "success")

    def test_order_history_lists_items_and_payment_newest_first(self) -> None:
        _place(self.db, method="cod", customer_id="cust_1", name="Dosa")
        _place(self.db, method="upi", customer_id="cust_1", name="Biryani")
        result = main_api.list_orders(customer_id="cust_1", db=self.db)
        self.assertEqual(result["count"], 2)
        first = result["items"][0]
        self.assertIn("items", first)
        self.assertIn("total", first)
        self.assertIn("payment_method", first)
        self.assertIn("status", first)
        self.assertIn("created_at", first)
        self.assertEqual(first["items"][0]["name"], "Biryani")

    def test_order_history_tolerates_legacy_status(self) -> None:
        # Simulate a row written by an older build whose status is no longer a
        # valid OrderStatus value; listing must not raise (HTTP 500).
        self.db.add(m.Order(order_id="ord_legacy", customer_id="cust_1", status="new", created_at=1.0))
        self.db.commit()
        self.db.add(
            m.OrderItem(
                item_id="it_legacy",
                order_id="ord_legacy",
                product_id="p1",
                name="Legacy",
                quantity=1,
                rate=10,
                amount=10,
            )
        )
        self.db.commit()

        result = main_api.list_orders(customer_id="cust_1", db=self.db)
        self.assertEqual(result["count"], 1)
        self.assertEqual(result["items"][0]["status"], "draft")


if __name__ == "__main__":
    unittest.main()
