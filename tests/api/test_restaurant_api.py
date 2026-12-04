"""API endpoint tests for the M65 Restaurant router.

Exercises the FastAPI handler functions directly (schemas -> services ->
repositories -> SQLite), keeping the suite hermetic without an HTTP transport.
"""

from __future__ import annotations

import unittest

from fastapi import HTTPException
from sqlalchemy.orm import sessionmaker

from api.v1 import restaurants as restaurants_api
from core import database
from core.schemas.restaurant import (
    KotCreateRequest,
    KotItemRequest,
    MenuItemCreateRequest,
    RestaurantCreateRequest,
)


def _session():
    engine = database.create_engine_from_url("sqlite://")
    database.init_schema(engine=engine)
    return sessionmaker(bind=engine)()


class RestaurantApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_create_list_and_get_restaurant(self) -> None:
        restaurants_api.create_restaurant(
            RestaurantCreateRequest(restaurant_id="R1", name="Saffron", area="Jubilee Hills", prep_time_mins=20),
            db=self.db,
        )
        self.assertEqual(restaurants_api.list_restaurants(db=self.db)["count"], 1)
        got = restaurants_api.get_restaurant("R1", db=self.db)
        self.assertEqual(got["name"], "Saffron")
        self.assertEqual(got["area"], "Jubilee Hills")
        self.assertTrue(got["is_open"])
        self.assertEqual(got["prep_time_mins"], 20)

    def test_duplicate_restaurant_conflict(self) -> None:
        restaurants_api.create_restaurant(RestaurantCreateRequest(restaurant_id="R1", name="Saffron"), db=self.db)
        with self.assertRaises(HTTPException) as ctx:
            restaurants_api.create_restaurant(RestaurantCreateRequest(restaurant_id="R1", name="Dup"), db=self.db)
        self.assertEqual(ctx.exception.status_code, 409)

    def test_unknown_restaurant_not_found(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            restaurants_api.get_restaurant("NOPE", db=self.db)
        self.assertEqual(ctx.exception.status_code, 404)

    def test_toggle_restaurant_open(self) -> None:
        restaurants_api.create_restaurant(RestaurantCreateRequest(restaurant_id="R1", name="Saffron"), db=self.db)
        self.assertTrue(restaurants_api.get_restaurant("R1", db=self.db)["is_open"])
        self.assertFalse(restaurants_api.toggle_restaurant("R1", db=self.db)["is_open"])
        self.assertTrue(restaurants_api.toggle_restaurant("R1", db=self.db)["is_open"])


class MenuApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_add_and_list_menu_items(self) -> None:
        restaurants_api.create_restaurant(RestaurantCreateRequest(restaurant_id="R1", name="Saffron"), db=self.db)
        restaurants_api.add_menu_item(
            "R1",
            MenuItemCreateRequest(item_id="M1", name="Paneer Tikka", price="249.50", category="Starters"),
            db=self.db,
        )
        result = restaurants_api.list_menu_items("R1", db=self.db)
        self.assertEqual(result["count"], 1)
        self.assertEqual(result["items"][0]["item_id"], "M1")
        self.assertEqual(result["items"][0]["restaurant_id"], "R1")
        self.assertEqual(result["items"][0]["price"], "249.50")
        self.assertTrue(result["items"][0]["is_veg"])

    def test_menu_for_unknown_restaurant_not_found(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            restaurants_api.add_menu_item(
                "NOPE", MenuItemCreateRequest(item_id="M1", name="X", price="10"), db=self.db
            )
        self.assertEqual(ctx.exception.status_code, 404)

    def test_toggle_menu_item_availability(self) -> None:
        restaurants_api.create_restaurant(RestaurantCreateRequest(restaurant_id="R1", name="Saffron"), db=self.db)
        restaurants_api.add_menu_item("R1", MenuItemCreateRequest(item_id="M1", name="Dosa", price="99"), db=self.db)
        self.assertTrue(restaurants_api.list_menu_items("R1", db=self.db)["items"][0]["is_available"])
        self.assertFalse(restaurants_api.toggle_menu_item("R1", "M1", db=self.db)["is_available"])
        self.assertTrue(restaurants_api.toggle_menu_item("R1", "M1", db=self.db)["is_available"])


class KotApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_kot_advance_flow(self) -> None:
        restaurants_api.create_restaurant(RestaurantCreateRequest(restaurant_id="R1", name="Saffron"), db=self.db)
        restaurants_api.create_kot(
            "R1",
            KotCreateRequest(kot_id="K1", items=[KotItemRequest(menu_item_id="M1", name="Biryani", quantity="1", price="250")]),
            db=self.db,
        )
        self.assertEqual(restaurants_api.list_kots("R1", db=self.db)["count"], 1)
        self.assertEqual(restaurants_api.list_kots("R1", db=self.db)["items"][0]["status"], "new")

        for expected in ["accepted", "preparing", "ready", "out_for_delivery", "delivered"]:
            self.assertEqual(restaurants_api.advance_kot("R1", "K1", db=self.db)["status"], expected)

        # Once delivered it drops out of the active kitchen queue.
        self.assertEqual(restaurants_api.list_kots("R1", db=self.db)["count"], 0)
        with self.assertRaises(HTTPException) as ctx:
            restaurants_api.advance_kot("R1", "K1", db=self.db)
        self.assertEqual(ctx.exception.status_code, 409)

    def test_kot_for_unknown_restaurant_not_found(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            restaurants_api.create_kot(
                "NOPE",
                KotCreateRequest(items=[KotItemRequest(menu_item_id="M1", name="X", quantity="1", price="10")]),
                db=self.db,
            )
        self.assertEqual(ctx.exception.status_code, 404)

    def test_get_kot(self) -> None:
        restaurants_api.create_restaurant(RestaurantCreateRequest(restaurant_id="R1", name="Saffron"), db=self.db)
        restaurants_api.create_kot(
            "R1",
            KotCreateRequest(kot_id="K1", items=[KotItemRequest(menu_item_id="M1", name="Dosa", quantity="2", price="99")]),
            db=self.db,
        )
        kot = restaurants_api.get_kot("R1", "K1", db=self.db)
        self.assertEqual(kot["kot_id"], "K1")
        self.assertEqual(kot["status"], "new")
        self.assertEqual(kot["item_count"], 1)


if __name__ == "__main__":
    unittest.main()
