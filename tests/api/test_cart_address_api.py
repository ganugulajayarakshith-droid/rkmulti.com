"""API endpoint tests for cart persistence + saved delivery addresses.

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


def _add_item(db, cart_id, product_id="p1", quantity="2", rate="10", name="Tomato"):
    return main_api.add_cart_item(
        cart_id,
        main_api.CartItemRequest(product_id=product_id, quantity=quantity, rate=rate, name=name),
        db=db,
    )


class CartApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_create_and_get_cart(self) -> None:
        cart = main_api.create_cart(main_api.CartCreateRequest(customer_id="cust_1"), db=self.db)
        loaded = main_api.get_cart(cart["cart_id"], db=self.db)
        self.assertEqual(loaded["customer_id"], "cust_1")
        self.assertEqual(loaded["items"], [])

    def test_get_or_create_cart_by_customer(self) -> None:
        first = main_api.get_customer_cart("cust_1", db=self.db)
        second = main_api.get_customer_cart("cust_1", db=self.db)
        self.assertEqual(first["cart_id"], second["cart_id"])
        self.assertEqual(first["customer_id"], "cust_1")

    def test_add_item_persists_and_merges(self) -> None:
        cart = main_api.create_cart(main_api.CartCreateRequest(customer_id="cust_1"), db=self.db)
        _add_item(self.db, cart["cart_id"], product_id="p1", quantity="2", rate="10")
        _add_item(self.db, cart["cart_id"], product_id="p1", quantity="3", rate="10")
        result = main_api.get_cart(cart["cart_id"], db=self.db)
        self.assertEqual(len(result["items"]), 1)
        self.assertEqual(result["items"][0]["quantity"], "5.0000")
        self.assertEqual(result["items"][0]["name"], "Tomato")

    def test_update_item_quantity(self) -> None:
        cart = main_api.create_cart(main_api.CartCreateRequest(customer_id="cust_1"), db=self.db)
        added = _add_item(self.db, cart["cart_id"], quantity="2", rate="10")
        item_id = added["items"][0]["item_id"]
        updated = main_api.update_cart_item(
            cart["cart_id"], item_id, main_api.CartItemUpdateRequest(quantity="7"), db=self.db
        )
        self.assertEqual(updated["items"][0]["quantity"], "7.0000")

    def test_update_item_quantity_to_zero_removes(self) -> None:
        cart = main_api.create_cart(main_api.CartCreateRequest(customer_id="cust_1"), db=self.db)
        added = _add_item(self.db, cart["cart_id"], quantity="2", rate="10")
        item_id = added["items"][0]["item_id"]
        updated = main_api.update_cart_item(
            cart["cart_id"], item_id, main_api.CartItemUpdateRequest(quantity="0"), db=self.db
        )
        self.assertEqual(updated["items"], [])

    def test_remove_item(self) -> None:
        cart = main_api.create_cart(main_api.CartCreateRequest(customer_id="cust_1"), db=self.db)
        added = _add_item(self.db, cart["cart_id"], quantity="2", rate="10")
        item_id = added["items"][0]["item_id"]
        updated = main_api.remove_cart_item(cart["cart_id"], item_id, db=self.db)
        self.assertEqual(updated["items"], [])

    def test_delete_cart(self) -> None:
        cart = main_api.create_cart(main_api.CartCreateRequest(customer_id="cust_1"), db=self.db)
        result = main_api.delete_cart(cart["cart_id"], db=self.db)
        self.assertTrue(result["deleted"])
        with self.assertRaises(HTTPException) as ctx:
            main_api.get_cart(cart["cart_id"], db=self.db)
        self.assertEqual(ctx.exception.status_code, 404)

    def test_unknown_cart_item_returns_404(self) -> None:
        cart = main_api.create_cart(main_api.CartCreateRequest(customer_id="cust_1"), db=self.db)
        with self.assertRaises(HTTPException) as ctx:
            main_api.update_cart_item(
                cart["cart_id"], "missing", main_api.CartItemUpdateRequest(quantity="1"), db=self.db
            )
        self.assertEqual(ctx.exception.status_code, 404)


class AddressApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def _create(self, line1="12 MG Road", *, is_default=False, customer_id="cust_1", pincode="500001"):
        return main_api.create_address(
            main_api.AddressCreateRequest(
                customer_id=customer_id, line1=line1, city="Hyderabad", state="Telangana",
                pincode=pincode, is_default=is_default,
            ),
            db=self.db,
        )

    def test_create_and_list_address(self) -> None:
        addr = self._create()
        self.assertEqual(addr["customer_id"], "cust_1")
        result = main_api.list_addresses(customer_id="cust_1", db=self.db)
        self.assertEqual(result["count"], 1)
        self.assertEqual(result["items"][0]["address_id"], addr["address_id"])

    def test_invalid_pincode_rejected(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            self._create(pincode="123")
        self.assertEqual(ctx.exception.status_code, 400)

    def test_default_address_is_unique_and_first(self) -> None:
        a = self._create(line1="A", is_default=True)
        b = self._create(line1="B", is_default=True)
        result = main_api.list_addresses(customer_id="cust_1", db=self.db)
        defaults = [x for x in result["items"] if x["is_default"]]
        self.assertEqual([x["address_id"] for x in defaults], [b["address_id"]])
        self.assertEqual(result["items"][0]["address_id"], b["address_id"])

    def test_set_default_and_update_and_delete(self) -> None:
        a = self._create(line1="A")
        b = self._create(line1="B")
        updated = main_api.set_default_address(a["address_id"], db=self.db)
        self.assertTrue(updated["is_default"])

        changed = main_api.update_address(
            a["address_id"], main_api.AddressUpdateRequest(line1="New Line"), db=self.db
        )
        self.assertEqual(changed["line1"], "New Line")

        self.assertTrue(main_api.delete_address(b["address_id"], db=self.db)["deleted"])
        result = main_api.list_addresses(customer_id="cust_1", db=self.db)
        self.assertEqual(result["count"], 1)


class OrderAddressApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_order_persists_delivery_address_snapshot(self) -> None:
        addr = main_api.create_address(
            main_api.AddressCreateRequest(
                customer_id="cust_1", line1="12 MG Road", city="Hyderabad", pincode="500001"
            ),
            db=self.db,
        )
        order = main_api.place_order(
            main_api.OrderPlaceRequest(
                customer_id="cust_1",
                items=[main_api.CartItemRequest(product_id="p1", quantity="2", rate="50", name="Dosa")],
                address_id=addr["address_id"],
            ),
            db=self.db,
        )
        self.assertEqual(order["delivery_address_id"], addr["address_id"])
        self.assertEqual(order["delivery_address_text"], "12 MG Road, Hyderabad, 500001")

    def test_order_accepts_inline_address(self) -> None:
        order = main_api.place_order(
            main_api.OrderPlaceRequest(
                customer_id="cust_1",
                items=[main_api.CartItemRequest(product_id="p1", quantity="1", rate="99", name="Dosa")],
                delivery_address="Door 1, Kukatpally",
            ),
            db=self.db,
        )
        self.assertEqual(order["delivery_address_text"], "Door 1, Kukatpally")
        self.assertIsNone(order["delivery_address_id"])

    def test_order_unknown_address_returns_404(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            main_api.place_order(
                main_api.OrderPlaceRequest(
                    customer_id="cust_1",
                    items=[main_api.CartItemRequest(product_id="p1", quantity="1", rate="99", name="Dosa")],
                    address_id="missing",
                ),
                db=self.db,
            )
        self.assertEqual(ctx.exception.status_code, 404)


if __name__ == "__main__":
    unittest.main()

