"""API tests for idempotent demo seeding + the /seed + /health helpers."""

from __future__ import annotations

import os

os.environ.setdefault("JWT_SECRET_KEY", "test-secret-key")

import unittest

from sqlalchemy.orm import sessionmaker

import main as main_api
from core import database
from core import repositories as repos


def _session():
    engine = database.create_engine_from_url("sqlite://")
    database.init_schema(engine=engine)
    return sessionmaker(bind=engine)()


class SeedApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_seed_populates_restaurants_and_menu(self) -> None:
        summary = main_api._seed(self.db)
        self.assertEqual(summary["restaurants"], 2)
        self.assertEqual(summary["menu_items"], 12)

        restaurant_repo = repos.RestaurantRepository(self.db)
        names = {r.name for r in restaurant_repo.list_restaurants()}
        self.assertIn("RK Kitchen Addagutta", names)
        self.assertIn("RK Tiffins", names)

        addagutta_menu = restaurant_repo.list_menu_items("rst_addagutta")
        self.assertEqual(len(addagutta_menu), 6)
        self.assertEqual(addagutta_menu[0].name, "Veg Thali")

    def test_seed_is_idempotent(self) -> None:
        main_api._seed(self.db)
        second = main_api._seed(self.db)
        self.assertEqual(second["restaurants"], 0)
        self.assertEqual(second["menu_items"], 0)
        self.assertEqual(second["users"], 0)
        self.assertEqual(second["products"], 0)

        restaurant_repo = repos.RestaurantRepository(self.db)
        self.assertEqual(len(restaurant_repo.list_restaurants()), 2)
        self.assertEqual(len(restaurant_repo.list_menu_items("rst_addagutta")), 6)

    def test_seed_endpoint_returns_summary(self) -> None:
        result = main_api.seed(db=self.db)
        self.assertIn("restaurants", result)
        self.assertIn("menu_items", result)
        self.assertEqual(result["restaurants"], 2)

        again = main_api.seed(db=self.db)
        self.assertEqual(again["restaurants"], 0)

    def test_seed_repairs_partial_menu(self) -> None:
        # Simulate a partial previous seed: restaurant exists, menu is missing.
        repo = repos.RestaurantRepository(self.db)
        from modules.m65_restaurant.restaurant import Restaurant

        repo.add_restaurant(Restaurant("rst_addagutta", "RK Kitchen Addagutta", area="Addagutta"))
        self.assertEqual(len(repo.list_menu_items("rst_addagutta")), 0)

        summary = main_api._seed(self.db)
        self.assertEqual(summary["restaurants"], 1)  # only the missing Tiffins added
        self.assertEqual(summary["menu_items"], 12)
        self.assertEqual(len(repo.list_menu_items("rst_addagutta")), 6)

    def test_seed_populates_demo_orders_idempotently(self) -> None:
        summary = main_api._seed(self.db)
        self.assertEqual(summary["orders"], 2)

        orders = repos.OrderRepository(self.db).list("cust_demo")
        self.assertEqual(len(orders), 2)
        self.assertEqual({o.customer_id for o in orders}, {"cust_demo"})

        second = main_api._seed(self.db)
        self.assertEqual(second["orders"], 0)


if __name__ == "__main__":
    unittest.main()
