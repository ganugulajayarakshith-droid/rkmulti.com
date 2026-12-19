"""API endpoint tests for payment gateway (Razorpay), admin access controls,
order-status updates, and B2B bulk-enquiry / credit requests.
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


def _place(db, *, method="cod", customer_id="cust_1"):
    return main_api.place_order(
        main_api.OrderPlaceRequest(
            customer_id=customer_id,
            items=[main_api.CartItemRequest(product_id="p1", quantity="2", rate="99", name="Dosa")],
            payment_method=method,
        ),
        db=db,
    )


def _admin_auth(db):
    main_api._seed(db)
    login = main_api.login(main_api.LoginRequest(username="admin", password="admin123"), db=db)
    return "Bearer " + login["access_token"]


def _customer_auth(db):
    main_api.register(main_api.RegisterRequest(username="cust1", password="pw"), db=db)
    login = main_api.login(main_api.LoginRequest(username="cust1", password="pw"), db=db)
    return "Bearer " + login["access_token"]


class RazorpayPaymentApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_order_creation_mocked_without_keys(self) -> None:
        order = _place(self.db, method="razorpay")
        rz = main_api.create_razorpay_order(main_api.RazorpayOrderRequest(order_id=order["order_id"]), db=self.db)
        self.assertTrue(rz["mock"])
        self.assertTrue(rz["razorpay_order_id"].startswith("order_mock_"))
        self.assertEqual(rz["amount_paise"], 19800)
        self.assertEqual(rz["order_id"], order["order_id"])

    def test_verify_marks_order_payment_success(self) -> None:
        order = _place(self.db, method="razorpay")
        rz = main_api.create_razorpay_order(main_api.RazorpayOrderRequest(order_id=order["order_id"]), db=self.db)
        verified = main_api.verify_razorpay_payment(
            main_api.RazorpayVerifyRequest(
                order_id=order["order_id"],
                razorpay_order_id=rz["razorpay_order_id"],
                razorpay_payment_id="pay_mock_123",
                razorpay_signature="mock-signature",
            ),
            db=self.db,
        )
        self.assertTrue(verified["verified"])
        updated = main_api.get_order(order["order_id"], db=self.db)
        self.assertEqual(updated["payment_status"], "success")

    def test_unknown_razorpay_order_returns_404(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            main_api.create_razorpay_order(main_api.RazorpayOrderRequest(order_id="missing"), db=self.db)
        self.assertEqual(ctx.exception.status_code, 404)

    def test_signature_math_detects_tampering(self) -> None:
        sig = main_api.razorpay_signature("order_1", "pay_1", "secret")
        self.assertTrue(main_api.razorpay_verify_signature("order_1", "pay_1", sig, "secret"))
        self.assertFalse(main_api.razorpay_verify_signature("order_2", "pay_1", sig, "secret"))
        self.assertFalse(main_api.razorpay_verify_signature("order_1", "pay_1", "bad", "secret"))


class AdminAccessControlTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_order_status_requires_admin(self) -> None:
        order = _place(self.db)
        customer = _customer_auth(self.db)
        with self.assertRaises(HTTPException) as ctx:
            main_api.update_order_status(
                order["order_id"], main_api.OrderStatusRequest(status="confirmed"), authorization=customer, db=self.db
            )
        self.assertEqual(ctx.exception.status_code, 403)

        admin = _admin_auth(self.db)
        updated = main_api.update_order_status(
            order["order_id"], main_api.OrderStatusRequest(status="confirmed"), authorization=admin, db=self.db
        )
        self.assertEqual(updated["status"], "confirmed")

    def test_product_write_requires_admin(self) -> None:
        customer = _customer_auth(self.db)
        with self.assertRaises(HTTPException) as ctx:
            main_api.create_product(
                main_api.ProductCreateRequest(product_id="prd_x", name="X"), authorization=customer, db=self.db
            )
        self.assertEqual(ctx.exception.status_code, 403)

        admin = _admin_auth(self.db)
        result = main_api.create_product(
            main_api.ProductCreateRequest(product_id="prd_x", name="X", price="10", stock=5),
            authorization=admin,
            db=self.db,
        )
        self.assertEqual(result["product_id"], "prd_x")

    def test_admin_orders_endpoint_requires_admin(self) -> None:
        customer = _customer_auth(self.db)
        with self.assertRaises(HTTPException) as ctx:
            main_api.list_admin_orders(authorization=customer, db=self.db)
        self.assertEqual(ctx.exception.status_code, 403)

        order = _place(self.db, customer_id="cust_1")
        admin = _admin_auth(self.db)
        result = main_api.list_admin_orders(authorization=admin, db=self.db)
        self.assertIn(order["order_id"], [o["order_id"] for o in result["items"]])

    def test_admin_enquiries_endpoint_requires_admin(self) -> None:
        main_api.create_enquiry(main_api.B2BEnquiryCreateRequest(name="Acme"), db=self.db)
        customer = _customer_auth(self.db)
        with self.assertRaises(HTTPException) as ctx:
            main_api.list_admin_enquiries(authorization=customer, db=self.db)
        self.assertEqual(ctx.exception.status_code, 403)

        admin = _admin_auth(self.db)
        result = main_api.list_admin_enquiries(authorization=admin, db=self.db)
        self.assertEqual(result["count"], 1)


class B2BEnquiryApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_create_bulk_enquiry(self) -> None:
        enq = main_api.create_enquiry(
            main_api.B2BEnquiryCreateRequest(name="Acme Corp", company="Acme", phone="9999999999", message="Need 500kg"),
            db=self.db,
        )
        self.assertEqual(enq["status"], "new")
        self.assertEqual(enq["enquiry_type"], "bulk")
        self.assertTrue(enq["enquiry_id"].startswith("enq_"))

    def test_invalid_enquiry_type_rejected(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            main_api.create_enquiry(main_api.B2BEnquiryCreateRequest(name="X", enquiry_type="nope"), db=self.db)
        self.assertEqual(ctx.exception.status_code, 400)

    def test_credit_enquiry_ties_to_order(self) -> None:
        order = _place(self.db, method="cod")
        enq = main_api.create_enquiry(
            main_api.B2BEnquiryCreateRequest(name="Hotel", enquiry_type="credit", order_id=order["order_id"]),
            db=self.db,
        )
        self.assertEqual(enq["order_id"], order["order_id"])
        updated = main_api.get_order(order["order_id"], db=self.db)
        self.assertEqual(updated["payment_method"], "credit")

    def test_admin_update_enquiry_status(self) -> None:
        enq = main_api.create_enquiry(main_api.B2BEnquiryCreateRequest(name="Acme"), db=self.db)
        admin = _admin_auth(self.db)
        updated = main_api.update_enquiry(
            enq["enquiry_id"], main_api.B2BEnquiryUpdateRequest(status="approved"), authorization=admin, db=self.db
        )
        self.assertEqual(updated["status"], "approved")


if __name__ == "__main__":
    unittest.main()

