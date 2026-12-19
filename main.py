"""FastAPI entrypoint for RK Multi (Rathnakrishna Multi Pvt Ltd).

Serves the mobile-first customer + kitchen PWA and the versioned REST APIs.

Unversioned endpoints:

* ``/``                      - PWA app shell (customer + kitchen views)
* ``/privacy``               - Play Store privacy policy (HTML)
* ``/health``                - liveness / health check
* ``/manifest.json``         - PWA web app manifest
* ``/sw.js``                 - service worker
* ``/docs``, ``/openapi.json`` - interactive OpenAPI documentation (auto)

Versioned APIs under ``API_V1_PREFIX`` (default ``/api/v1``):

* ``/auth/*``                - M03 identity: register, login, logout, me
* ``/products*``             - M05 product catalog (CRUD + filters)
* ``/cart*``                 - M11 cart / basket
* ``/orders*``               - M12 order placement + "My Orders"
* ``/weighings*``            - M10 weighing / variable quantity
* ``/bills*``                - M13 billing / invoice (GST engine)
* ``/restaurants*``          - M65 multi-restaurant / menu / kitchen order queue

Run from the ``commerce_platform`` directory::

    uvicorn main:app --reload

Persistent state lives in PostgreSQL via ``core.database`` (SQLAlchemy)
and ``core.repositories``. The schema is created and demo data is seeded on
first startup.
"""

from __future__ import annotations

import base64
import hashlib
import json
import logging
import os
import sys
import time
import urllib.parse
import urllib.request
import uuid
from contextlib import asynccontextmanager
from decimal import Decimal
from typing import Any, Dict, List, Optional

# Make ``modules`` / ``core`` importable as top-level packages regardless of
# the current working directory (the domain layer imports ``modules.*``).
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException, Query  # noqa: E402
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, Response  # noqa: E402
from fastapi.middleware.cors import CORSMiddleware  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from core import repositories as repos  # noqa: E402
from core import models as m  # noqa: E402
from core.database import get_db, get_session_factory, init_db  # noqa: E402
from core.jwt import JWTError, create_access_token, decode_access_token  # noqa: E402
from core.settings import get_settings  # noqa: E402
from api.v1 import (  # noqa: E402
    analytics_router,
    franchise_finance_router,
    governance_router,
    restaurants_router,
    territories_router,
)
from modules.m02_business.business_line import BusinessLine  # noqa: E402
from modules.m03_identity.user import User  # noqa: E402
from modules.m03_identity.user_session import UserSession  # noqa: E402
from modules.m04_customer.customer import Customer  # noqa: E402
from modules.m04_customer.customer_address import CustomerAddress  # noqa: E402
from modules.m05_catalog.product import Product  # noqa: E402
from modules.m10_weighing.weighing import Weighing, new_weighing  # noqa: E402
from modules.m10_weighing.weight_record import WeightRecord, WeightRecordLog  # noqa: E402
from modules.m11_cart.cart import Cart  # noqa: E402
from modules.m11_cart.cart_item import CartItem  # noqa: E402
from modules.m12_order.order import Order  # noqa: E402
from modules.m12_order.order_item import OrderItem  # noqa: E402
from modules.m12_order.order_status import can_transition  # noqa: E402
from modules.m13_billing.bill import Bill  # noqa: E402
from modules.m13_billing.billing_engine import BillingEngine, BillingSummary  # noqa: E402
from modules.m13_billing.invoice_item import InvoiceItem  # noqa: E402
from modules.m65_restaurant.menu_item import MenuItem  # noqa: E402
from modules.m65_restaurant.restaurant import Restaurant  # noqa: E402
from modules.m14_payment.payment_method import PaymentMethod  # noqa: E402
from modules.m14_payment.payment_verification import PaymentVerification  # noqa: E402

logger = logging.getLogger("commerce_platform.main")

APP_VERSION = "0.2.0"
SESSION_TTL_SECONDS = 3600
SETTINGS = get_settings()
STATIC_DIR = os.path.join(_HERE, "static")

PRIVACY_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Privacy Policy — RK Multi</title>
<style>
  body { font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
         max-width: 760px; margin: 40px auto; padding: 0 20px; line-height: 1.6;
         color: #1f2937; }
  h1 { font-size: 1.9rem; margin-bottom: 0.25rem; }
  h2 { font-size: 1.25rem; margin-top: 1.6em; color: #0f172a; }
  .muted { color: #6b7280; }
  a { color: #2563eb; }
</style>
</head>
<body>
<h1>Privacy Policy</h1>
<p class="muted">RK Multi &mdash; Rathnakrishna Multi Pvt Ltd</p>
<p><strong>Effective date:</strong> December 3, 2026</p>
<p>RK Multi ("we", "our", or "us") is operated by Rathnakrishna Multi Pvt Ltd.
This Privacy Policy explains what information we collect, how we use it, and
the choices you have when you use the RK Multi application and website.</p>

<h2>1. Information We Collect</h2>
<p>We collect information you provide directly &mdash; such as your name, phone
number, email address, delivery address, and order details &mdash; when you
register, place an order, or contact support. We also collect limited technical
information (device type, operating system, app version, and crash logs) to
keep the service reliable, and basic usage data such as which restaurants and
menu items you view.</p>

<h2>2. How We Use Your Information</h2>
<p>We use your information to process and deliver orders, provide customer
support, personalise your experience, improve our services, and comply with
legal obligations. We do not sell your personal information to third parties.</p>

<h2>3. Sharing of Information</h2>
<p>We share information only with service partners who help us operate &mdash;
such as delivery partners and payment processors &mdash; and where disclosure is
required by law or necessary to protect the rights, property, or safety of our
users and the public.</p>

<h2>4. Data Retention</h2>
<p>We retain your personal information only for as long as necessary to fulfil
the purposes described in this policy, including to meet legal, accounting, or
reporting obligations. When it is no longer needed, we delete or anonymise it.</p>

<h2>5. Data Security</h2>
<p>We use reasonable technical and organisational safeguards to protect your
data against unauthorised access, alteration, disclosure, or destruction.
However, no method of transmission over the internet is completely secure.</p>

<h2>6. Children's Privacy</h2>
<p>Our services are not directed to children under the age of 13, and we do not
knowingly collect personal information from children. If you believe a child
has provided us with personal information, please contact us and we will delete
it.</p>

<h2>7. Your Rights</h2>
<p>You may request access to, correction of, or deletion of your personal
information, or withdraw consent where applicable, by contacting us at the
address below. We will respond to your request within a reasonable timeframe.</p>

<h2>8. Third-Party Links</h2>
<p>Our service may contain links to third-party websites or services. We are not
responsible for the privacy practices of those third parties, and we encourage
you to review their privacy policies.</p>

<h2>9. Changes to This Policy</h2>
<p>We may update this Privacy Policy from time to time. When we do, we will
revise the "Effective date" above. Your continued use of the service after any
changes means you accept the updated policy.</p>

<h2>10. Contact Us</h2>
<p>Rathnakrishna Multi Pvt Ltd<br>
Email: <a href="mailto:privacy@rkmulti.in">privacy@rkmulti.in</a></p>
<p>For any questions about this policy, please reach out to our support team.</p>
</body>
</html>
"""


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Bootstrap schema and seed demo data on startup (best-effort)."""
    session = None
    try:
        init_db()
        session = get_session_factory()()
        _seed(session)
        logger.info("database schema initialized and demo data seeded")
    except Exception as exc:  # noqa: BLE001 - don't crash boot on bad creds
        logger.exception("database initialization skipped: %s", exc)
    finally:
        if session is not None:
            session.close()
    yield


app = FastAPI(
    title=SETTINGS.app_name,
    description="RK Multi customer + kitchen PWA and REST APIs: auth, catalog, "
    "cart, orders, billing, and multi-restaurant menu / kitchen order queue (KOT). "
    f"All versioned endpoints are mounted under {SETTINGS.api_v1_prefix}.",
    version=APP_VERSION,
    lifespan=lifespan,
)

# CORS: allow the web admin dashboard and Android/iOS mobile apps to call the
# API without CORS errors. Origins are configurable via ``CORS_ORIGINS`` in
# ``.env`` (defaults to ``*`` for development; restrict in production).
app.add_middleware(
    CORSMiddleware,
    allow_origins=SETTINGS.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Versioned router for the core M01-M13 HTTP endpoints.
router = APIRouter(prefix=SETTINGS.api_v1_prefix)

# Phase 3 (M61-M64) enterprise routers, mounted under the same version prefix.
app.include_router(franchise_finance_router, prefix=SETTINGS.api_v1_prefix)
app.include_router(territories_router, prefix=SETTINGS.api_v1_prefix)
app.include_router(analytics_router, prefix=SETTINGS.api_v1_prefix)
app.include_router(governance_router, prefix=SETTINGS.api_v1_prefix)
app.include_router(restaurants_router, prefix=SETTINGS.api_v1_prefix)

# Serve the RK Multi PWA assets (JS/CSS/icons) and the app shell.
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def _require_session(db: Session, session_id: str) -> UserSession:
    session = repos.SessionRepository(db).get(session_id)
    if session is None or session.is_expired():
        raise HTTPException(status_code=401, detail="AUTH-0001: missing or expired session")
    return session


def _require_bearer(db: Session, authorization: Optional[str]) -> User:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="AUTH-0006: missing bearer token")
    token = authorization[7:].strip()
    try:
        payload = decode_access_token(
            token,
            secret=SETTINGS.jwt_secret_key,
            algorithm=SETTINGS.jwt_algorithm,
        )
    except JWTError as exc:
        raise HTTPException(status_code=401, detail=f"AUTH-0007: invalid token ({exc.code})")
    user = repos.UserRepository(db).get(payload.get("sub"))
    if user is None:
        raise HTTPException(status_code=404, detail="AUTH-0005: user not found")
    return user


def _require_admin(db: Session, authorization: Optional[str]) -> User:
    """Require a valid bearer token whose user carries the ``admin`` role."""
    user = _require_bearer(db, authorization)
    if "admin" not in (user.roles or []):
        raise HTTPException(status_code=403, detail="AUTH-0010: admin role required")
    return user


RAZORPAY_ORDERS_URL = "https://api.razorpay.com/v1/orders"


def _razorpay_enabled() -> bool:
    return bool(SETTINGS.razorpay_key_id and SETTINGS.razorpay_key_secret)


def razorpay_signature(order_id: str, payment_id: str, secret: str) -> str:
    """Return the Razorpay HMAC-SHA256 signature for ``order_id|payment_id``."""
    return PaymentVerification.sign(f"{order_id}|{payment_id}", secret)


def razorpay_verify_signature(order_id: str, payment_id: str, signature: str, secret: str) -> bool:
    """Verify a Razorpay payment signature (constant-time comparison)."""
    return PaymentVerification.verify_signature(f"{order_id}|{payment_id}", signature, secret)


def _razorpay_create_order(amount_paise: int, receipt: str) -> Dict[str, Any]:
    """Create a Razorpay order, or return a mock when keys are absent/unusable."""
    if not _razorpay_enabled():
        return {
            "id": f"order_mock_{uuid.uuid4().hex[:12]}",
            "amount": amount_paise,
            "currency": "INR",
            "key": "",
            "mock": True,
        }
    auth = base64.b64encode(
        f"{SETTINGS.razorpay_key_id}:{SETTINGS.razorpay_key_secret}".encode("utf-8")
    ).decode("ascii")
    payload = json.dumps(
        {"amount": amount_paise, "currency": "INR", "receipt": receipt}
    ).encode("utf-8")
    req = urllib.request.Request(
        RAZORPAY_ORDERS_URL,
        data=payload,
        method="POST",
        headers={"Authorization": f"Basic {auth}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return {
            "id": data["id"],
            "amount": int(data["amount"]),
            "currency": data["currency"],
            "key": SETTINGS.razorpay_key_id,
            "mock": False,
        }
    except Exception as exc:  # noqa: BLE001 - graceful fallback to mock
        logger.warning("Razorpay order creation failed; falling back to mock: %s", exc)
        return {
            "id": f"order_mock_{uuid.uuid4().hex[:12]}",
            "amount": amount_paise,
            "currency": "INR",
            "key": "",
            "mock": True,
            "fallback": True,
        }


def _razorpay_verify(order_id: str, payment_id: str, signature: str) -> bool:
    """Verify a Razorpay signature; in mock mode (no keys) accept it."""
    if not signature:
        return False
    if not _razorpay_enabled():
        return True
    return razorpay_verify_signature(order_id, payment_id, signature, SETTINGS.razorpay_key_secret)


def _issue_session(db: Session, user: User) -> Dict[str, Any]:
    session = UserSession(
        None,
        user.user_id,
        token=uuid.uuid4().hex,
        expires_at=time.time() + SESSION_TTL_SECONDS,
    )
    repos.SessionRepository(db).add(session)
    access_token = create_access_token(
        user.user_id,
        secret=SETTINGS.jwt_secret_key,
        algorithm=SETTINGS.jwt_algorithm,
        expires_in_seconds=SETTINGS.jwt_access_token_expire_minutes * 60,
        extra={"sid": session.session_id, "roles": sorted(user.roles or [])},
    )
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "token": session.token,
        "session_id": session.session_id,
        "expires_at": session.expires_at,
        "user": user.to_dict(),
    }


def _parse_business_line(value: Optional[str]) -> Optional[str]:
    return BusinessLine.parse(value).value if value else None


def _cart_dict(cart: Cart) -> Dict[str, Any]:
    data = cart.to_dict()
    data["items"] = [item.to_dict() for item in cart.items]
    return data


def _order_dict(order: Order) -> Dict[str, Any]:
    data = order.to_dict()
    data["items"] = [item.to_dict() for item in order.items]
    return data


def _weighing_dict(weighing: Weighing) -> Dict[str, Any]:
    data = weighing.to_dict()
    data.update(
        {
            "scale_id": weighing.scale_id,
            "operator": weighing.operator,
            "weighed_at": weighing.weighed_at,
        }
    )
    return data


def _weight_record_dict(record: WeightRecord) -> Dict[str, Any]:
    return {
        "record_id": record.record_id,
        "item_ref": record.item_ref,
        "weight": str(record.weight),
        "unit": record.unit,
        "scale_id": record.scale_id,
        "recorded_at": record.recorded_at,
    }


def _bill_dict(bill: Bill, summary: Optional[BillingSummary] = None) -> Dict[str, Any]:
    data = bill.to_dict()
    data["items"] = [item.to_dict() for item in bill.items]
    if summary is not None:
        data["taxable"] = str(summary.taxable)
        data["tax_breakdown"] = {
            "cgst": str(summary.tax_breakdown.cgst),
            "sgst": str(summary.tax_breakdown.sgst),
            "igst": str(summary.tax_breakdown.igst),
            "total_tax": str(summary.tax_breakdown.total_tax),
        }
    return data


# ---------------------------------------------------------------------------
# Request models
# ---------------------------------------------------------------------------
class RegisterRequest(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None


class LoginRequest(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    password: str


class QuickLoginRequest(BaseModel):
    role: str = "customer"


class ProductCreateRequest(BaseModel):
    product_id: str
    name: str
    category_id: Optional[str] = None
    subcategory_id: Optional[str] = None
    unit: str = "piece"
    sku: str = ""
    business_line: Optional[str] = None
    description: str = ""
    is_active: bool = True
    price: Optional[Decimal] = None
    stock: Optional[int] = None


class ProductUpdateRequest(BaseModel):
    name: Optional[str] = None
    category_id: Optional[str] = None
    subcategory_id: Optional[str] = None
    unit: Optional[str] = None
    sku: Optional[str] = None
    business_line: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None
    price: Optional[Decimal] = None
    stock: Optional[int] = None


class CartCreateRequest(BaseModel):
    customer_id: Optional[str] = None


class CartItemRequest(BaseModel):
    product_id: str
    quantity: Decimal
    rate: Decimal
    unit: str = "piece"
    name: Optional[str] = None


class CartItemUpdateRequest(BaseModel):
    quantity: Decimal


class AddressCreateRequest(BaseModel):
    customer_id: str
    line1: str
    line2: str = ""
    city: str = ""
    state: str = ""
    pincode: str = ""
    latitude: Optional[Decimal] = None
    longitude: Optional[Decimal] = None
    is_default: bool = False


class AddressUpdateRequest(BaseModel):
    line1: Optional[str] = None
    line2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None
    latitude: Optional[Decimal] = None
    longitude: Optional[Decimal] = None
    is_default: Optional[bool] = None


class OrderPlaceRequest(BaseModel):
    customer_id: str
    cart_id: Optional[str] = None
    items: Optional[List[CartItemRequest]] = None
    business_line: Optional[str] = None
    payment_method: str = "cod"
    restaurant_id: Optional[str] = None
    address_id: Optional[str] = None
    delivery_address: Optional[str] = None


class OrderStatusRequest(BaseModel):
    status: str


class PaymentStatusRequest(BaseModel):
    status: str


class RazorpayOrderRequest(BaseModel):
    order_id: str


class RazorpayVerifyRequest(BaseModel):
    order_id: str
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str


class B2BEnquiryCreateRequest(BaseModel):
    name: str = Field(min_length=1)
    company: str = ""
    email: str = ""
    phone: str = ""
    enquiry_type: str = "bulk"  # bulk | credit
    message: str = ""
    items: Optional[List[Dict[str, Any]]] = None
    order_id: Optional[str] = None


class B2BEnquiryUpdateRequest(BaseModel):
    status: str


class WeighingRequest(BaseModel):
    item_ref: str
    ordered_quantity: Decimal
    actual_weight: Decimal
    unit: str = "kg"
    scale_id: Optional[str] = None
    operator: Optional[str] = None


class BillItemRequest(BaseModel):
    product_id: str
    description: str = ""
    quantity: Decimal
    rate: Decimal
    tax_rate: Decimal = Decimal("0")


class BillCreateRequest(BaseModel):
    customer_id: Optional[str] = None
    items: List[BillItemRequest]
    discount_percent: Optional[Decimal] = None
    interstate: bool = False


# ---------------------------------------------------------------------------
# Seed data (idempotent — each block seeds itself exactly once)
# ---------------------------------------------------------------------------
def _seed(db: Session) -> Dict[str, Any]:
    """Idempotently seed demo users, catalog, restaurants, and order history.

    Every record is checked before insert so re-running (on startup or via
    ``/seed``) against a fresh or already-populated database never raises or
    duplicates rows. Returns a summary of what was created in this call.
    """
    summary: Dict[str, Any] = {
        "users": 0,
        "customers": 0,
        "products": 0,
        "restaurants": 0,
        "menu_items": 0,
        "orders": 0,
    }

    user_repo = repos.UserRepository(db)

    if user_repo.find_by_username("demo") is None:
        user_repo.add(
            User(
                "usr_demo",
                "demo",
                email="demo@commerce.local",
                phone="9000000000",
                customer_id="cust_demo",
                hashed_password=_hash_password("demo123"),
                roles=["customer"],
            )
        )
        summary["users"] += 1

    customer_repo = repos.CustomerRepository(db)
    if customer_repo.get("cust_demo") is None:
        customer_repo.add(
            Customer(
                "cust_demo",
                "Demo Customer",
                phone="9000000000",
                email="demo@commerce.local",
            )
        )
        summary["customers"] += 1

    # Vendor/kitchen demo login (idempotent — independent of customer seed).
    if user_repo.find_by_username("kitchen") is None:
        user_repo.add(
            User(
                "usr_kitchen",
                "kitchen",
                email="kitchen@commerce.local",
                phone="9000000001",
                hashed_password=_hash_password("kitchen123"),
                roles=["vendor", "kitchen"],
            )
        )
        summary["users"] += 1

    # Admin demo login (idempotent — powers the protected seller/admin panel).
    if user_repo.find_by_username("admin") is None:
        user_repo.add(
            User(
                "usr_admin",
                "admin",
                email="admin@commerce.local",
                phone="9000000002",
                hashed_password=_hash_password("admin123"),
                roles=["admin"],
            )
        )
        summary["users"] += 1

    product_repo = repos.ProductRepository(db)
    products = [
        Product("prd_veg_tomato", "Tomato", category_id="veg", subcategory_id="loose", unit="kg", sku="VEG-TOM-001", business_line="veg", description="Farm-fresh ripe tomatoes, sourced daily.", price=Decimal("40.00"), stock=120),
        Product("prd_veg_potato", "Potato", category_id="veg", subcategory_id="loose", unit="kg", sku="VEG-POT-002", business_line="veg", description="Everyday potatoes for curries and fries.", price=Decimal("32.00"), stock=200),
        Product("prd_fruit_apple", "Apple", category_id="fruits", unit="kg", sku="FRT-APL-001", business_line="fruits", description="Crisp, sweet apples from the orchard.", price=Decimal("140.00"), stock=80),
        Product("prd_fruit_banana", "Banana", category_id="fruits", unit="kg", sku="FRT-BAN-002", business_line="fruits", description="Naturally ripened bananas, rich in potassium.", price=Decimal("55.00"), stock=150),
        Product("prd_kirana_rice", "Basmati Rice", category_id="kirana", unit="kg", sku="KIR-RIC-001", business_line="kirana", description="Long-grain basmati rice, aged for aroma.", price=Decimal("185.00"), stock=60),
        Product("prd_kirana_toor", "Toor Dal", category_id="kirana", unit="kg", sku="KIR-DAL-002", business_line="kirana", description="Unpolished toor dal for daily cooking.", price=Decimal("150.00"), stock=70),
        Product("prd_water_can", "RO Water Can (20L)", category_id="water", unit="can", sku="WAT-CAN-020", business_line="ro_water", description="Purified RO drinking water, 20-litre can.", price=Decimal("80.00"), stock=90),
        Product("prd_alkaline_can", "Alkaline Water Can (20L)", category_id="water", unit="can", sku="WAT-ALK-020", business_line="alkaline_water", description="pH-balanced alkaline water, 20-litre can.", price=Decimal("120.00"), stock=40),
        Product("prd_dehyd_onion", "Dehydrated Onion Flakes", category_id="dehydration", unit="kg", sku="DEH-ONI-001", business_line="dehydration", description="Sun-dried onion flakes for cooking and export.", price=Decimal("260.00"), stock=25),
        Product("prd_dehyd_mango", "Dehydrated Mango Slices", category_id="dehydration", unit="kg", sku="DEH-MAN-002", business_line="dehydration", description="Naturally sweet dried mango slices.", price=Decimal("450.00"), stock=15),
        Product("prd_laundry_wash", "Laundry Wash & Fold", category_id="laundry", unit="kg", sku="LND-WSH-001", business_line="laundry", description="Wash, dry and fold service per kilogram.", price=Decimal("60.00"), stock=100),
    ]
    for product in products:
        existing = product_repo.get(product.product_id)
        if existing is None:
            product_repo.add(product)
            summary["products"] += 1
        else:
            # Backfill price/stock on rows seeded before those fields existed.
            changes: Dict[str, Any] = {}
            if getattr(existing, "price", None) is None and product.price is not None:
                changes["price"] = product.price
            if getattr(existing, "stock", None) is None and product.stock is not None:
                changes["stock"] = product.stock
            if changes:
                product_repo.update(product.product_id, **changes)
                summary["products"] += 1

    _seed_restaurants(db, summary)
    _seed_orders(db, summary)
    return summary


def _seed_restaurants(db: Session, summary: Optional[Dict[str, Any]] = None) -> None:
    """Seed two demo restaurants with menus (idempotent per record)."""
    if summary is None:
        summary = {}
    restaurant_repo = repos.RestaurantRepository(db)

    restaurants = [
        (
            Restaurant("rst_addagutta", "RK Kitchen Addagutta", area="Addagutta", is_open=True, prep_time_mins=20),
            [
                ("mnu_adda_thali", "Veg Thali", "149.00", "Meals", True),
                ("mnu_adda_biryani", "Veg Biryani", "199.00", "Main Course", True),
                ("mnu_adda_paneer", "Paneer Butter Masala", "249.00", "Main Course", True),
                ("mnu_adda_dosa", "Masala Dosa", "99.00", "Breakfast", True),
                ("mnu_adda_idli", "Idli (2 pcs)", "49.00", "Breakfast", True),
                ("mnu_adda_curd", "Curd Rice", "89.00", "Meals", True),
            ],
        ),
        (
            Restaurant("rst_tiffins", "RK Tiffins", area="Kukatpally", is_open=True, prep_time_mins=15),
            [
                ("mnu_tif_dosa", "Ghee Karam Dosa", "119.00", "Tiffins", True),
                ("mnu_tif_puri", "Puri (3 pcs)", "79.00", "Tiffins", True),
                ("mnu_tif_vada", "Medu Vada", "69.00", "Tiffins", True),
                ("mnu_tif_pongal", "Pongal", "99.00", "Tiffins", True),
                ("mnu_tif_chicken", "Chicken Biryani", "299.00", "Main Course", False),
                ("mnu_tif_coffee", "Filter Coffee", "39.00", "Beverages", True),
            ],
        ),
    ]

    for restaurant, menu in restaurants:
        if restaurant_repo.get_restaurant(restaurant.restaurant_id) is None:
            restaurant_repo.add_restaurant(restaurant)
            summary["restaurants"] = summary.get("restaurants", 0) + 1
        for position, (item_id, name, price, category, is_veg) in enumerate(menu, start=1):
            if restaurant_repo.get_menu_item(item_id) is None:
                restaurant_repo.add_menu_item(
                    MenuItem(
                        item_id,
                        restaurant.restaurant_id,
                        name,
                        price,
                        category=category,
                        is_veg=is_veg,
                        position=position,
                    )
                )
                summary["menu_items"] = summary.get("menu_items", 0) + 1


def _seed_orders(db: Session, summary: Optional[Dict[str, Any]] = None) -> None:
    """Seed demo order history for the demo customer (idempotent per record)."""
    if summary is None:
        summary = {}
    order_repo = repos.OrderRepository(db)

    demo_orders = [
        (
            "ord_demo_1",
            "rst_addagutta",
            [
                ("mnu_adda_thali", "Veg Thali", "149.00"),
                ("mnu_adda_dosa", "Masala Dosa", "99.00"),
            ],
            "delivered",
            time.time() - 3600,
        ),
        (
            "ord_demo_2",
            "rst_tiffins",
            [
                ("mnu_tif_dosa", "Ghee Karam Dosa", "119.00"),
                ("mnu_tif_coffee", "Filter Coffee", "39.00"),
            ],
            "confirmed",
            time.time() - 600,
        ),
    ]

    for order_id, restaurant_id, items, status, created_at in demo_orders:
        if order_repo.get(order_id) is None:
            order_repo.add(
                Order(
                    order_id,
                    "cust_demo",
                    items=[OrderItem(product_id, "1", price, name=name) for product_id, name, price in items],
                    status=status,
                    restaurant_id=restaurant_id,
                    created_at=created_at,
                )
            )
            summary["orders"] = summary.get("orders", 0) + 1


# ---------------------------------------------------------------------------
# Health / meta / PWA
# ---------------------------------------------------------------------------
@app.get("/privacy", response_class=HTMLResponse)
def privacy() -> HTMLResponse:
    """Play Store compliance — privacy policy page for RK Multi."""
    return HTMLResponse(content=PRIVACY_HTML, status_code=200)


@app.get("/health")
def health() -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        "status": "ok",
        "service": "commerce_platform",
        "version": APP_VERSION,
    }
    try:
        session = get_session_factory()()
        try:
            restaurant_repo = repos.RestaurantRepository(session)
            restaurants = restaurant_repo.list_restaurants()
            payload["seeded"] = len(restaurants) > 0
            payload["restaurants"] = len(restaurants)
            payload["menu_items"] = sum(
                len(restaurant_repo.list_menu_items(r.restaurant_id)) for r in restaurants
            )
        finally:
            session.close()
    except Exception as exc:  # noqa: BLE001 - report degraded state, don't 500
        payload["status"] = "degraded"
        payload["seeded"] = False
        payload["error"] = str(exc)
    return payload


@app.get("/seed")
def seed(db: Session = Depends(get_db)) -> Dict[str, Any]:
    """Idempotently (re)seed demo data. Safe to call repeatedly."""
    return _seed(db)


@app.get("/", include_in_schema=False)
def root() -> FileResponse:
    """Serve the mobile-first RK Multi customer + kitchen PWA."""
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


@app.get("/manifest.webmanifest", include_in_schema=False)
def webmanifest() -> FileResponse:
    return FileResponse(os.path.join(STATIC_DIR, "manifest.webmanifest"), media_type="application/manifest+json")


@app.get("/sw.js", include_in_schema=False)
def service_worker() -> FileResponse:
    return FileResponse(os.path.join(STATIC_DIR, "sw.js"), media_type="application/javascript")


@app.get("/manifest.json", include_in_schema=False)
def manifest_json() -> FileResponse:
    """Legacy alias for the PWA manifest (Play Store / older clients)."""
    return FileResponse(os.path.join(STATIC_DIR, "manifest.webmanifest"), media_type="application/manifest+json")


@app.get("/.well-known/apple-app-site-association", include_in_schema=False)
def apple_app_site_association() -> FileResponse:
    return FileResponse(
        os.path.join(STATIC_DIR, ".well-known", "apple-app-site-association"),
        media_type="application/json",
    )


@app.get("/.well-known/assetlinks.json", include_in_schema=False)
def android_assetlinks() -> FileResponse:
    return FileResponse(
        os.path.join(STATIC_DIR, ".well-known", "assetlinks.json"),
        media_type="application/json",
    )


# Well-known URLs (Play Store App Links / iOS universal links readiness).
app.mount("/.well-known", StaticFiles(directory=os.path.join(STATIC_DIR, ".well-known")), name="well-known")
# ---------------------------------------------------------------------------
# Auth / Login (M03 Identity & Access)
# ---------------------------------------------------------------------------
@router.post("/auth/register", status_code=201)
def register(req: RegisterRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    user_repo = repos.UserRepository(db)
    if user_repo.find_by_username(req.username) is not None:
        raise HTTPException(status_code=409, detail="AUTH-0002: username already exists")
    user_id = f"usr_{uuid.uuid4().hex[:8]}"
    customer_id = f"cust_{uuid.uuid4().hex[:8]}"
    user = User(
        user_id,
        req.username,
        email=req.email,
        phone=req.phone,
        customer_id=customer_id,
        hashed_password=_hash_password(req.password),
        roles=["customer"],
    )
    user_repo.add(user)
    customer = Customer(customer_id, req.name or req.username, phone=req.phone, email=req.email)
    repos.CustomerRepository(db).add(customer)
    return {"user": user.to_dict(), "customer": customer.to_dict()}


@router.post("/auth/login")
def login(req: LoginRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    repo = repos.UserRepository(db)
    user = None
    if req.username:
        user = repo.find_by_username(req.username)
    elif req.email:
        user = repo.find_by_email(req.email)
    elif req.phone:
        user = repo.find_by_phone(req.phone)
    else:
        raise HTTPException(status_code=401, detail="AUTH-0008: provide username, email, or phone")

    if user is None or user.hashed_password != _hash_password(req.password):
        raise HTTPException(status_code=401, detail="AUTH-0003: invalid username or password")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="AUTH-0004: user is not active")

    return _issue_session(db, user)


@router.post("/auth/quick-login")
def quick_login(req: QuickLoginRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    role = (req.role or "customer").strip().lower()
    if role in {"vendor", "kitchen"}:
        username = "kitchen"
    elif role == "customer":
        username = "demo"
    else:
        raise HTTPException(status_code=400, detail="AUTH-0009: role must be customer, vendor, or kitchen")

    user = repos.UserRepository(db).find_by_username(username)
    if user is None:
        raise HTTPException(status_code=404, detail="AUTH-0005: user not found (demo user missing)")
    return _issue_session(db, user)


@router.post("/auth/logout")
def logout(session_id: str = Query(..., description="Session id returned by /auth/login"), db: Session = Depends(get_db)) -> Dict[str, Any]:
    session_repo = repos.SessionRepository(db)
    session = session_repo.get(session_id)
    if session is not None:
        session.revoke()
        session_repo.save(session)
    return {"status": "ok", "session_id": session_id}


@router.get("/auth/me")
def me(
    session_id: Optional[str] = Query(None, description="Session id returned by /auth/login (legacy)"),
    authorization: Optional[str] = Header(None, description="Bearer <JWT access token>"),
    db: Session = Depends(get_db),
) -> Dict[str, Any]:
    if authorization:
        return _require_bearer(db, authorization).to_dict()
    if not session_id:
        raise HTTPException(status_code=401, detail="AUTH-0006: missing session_id or bearer token")
    session = _require_session(db, session_id)
    user = repos.UserRepository(db).get(session.user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="AUTH-0005: user not found")
    return user.to_dict()


# ---------------------------------------------------------------------------
# Product Catalog (M05)
# ---------------------------------------------------------------------------
@router.get("/products")
def list_products(
    business_line: Optional[str] = Query(None, description="Filter by business_line"),
    category_id: Optional[str] = Query(None, description="Filter by category_id"),
    q: Optional[str] = Query(None, description="Case-insensitive name substring"),
    sort: Optional[str] = Query(None, description="Sort: price_asc, price_desc, name_asc, name_desc"),
    db: Session = Depends(get_db),
) -> Dict[str, Any]:
    products = repos.ProductRepository(db).all()
    if business_line:
        try:
            normalized = BusinessLine.parse(business_line).value
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        products = [p for p in products if p.business_line == normalized]
    if category_id:
        products = [p for p in products if p.category_id == category_id]
    if q:
        needle = q.strip().lower()
        products = [p for p in products if needle in p.name.lower()]

    if sort:
        if sort == "price_asc":
            products.sort(key=lambda p: (p.price is None, p.price or Decimal("0")))
        elif sort == "price_desc":
            products.sort(key=lambda p: (p.price is None, -(p.price or Decimal("0"))))
        elif sort == "name_asc":
            products.sort(key=lambda p: p.name.lower())
        elif sort == "name_desc":
            products.sort(key=lambda p: p.name.lower(), reverse=True)
        else:
            raise HTTPException(status_code=400, detail=f"PRD-0005: unknown sort {sort!r}")
    return {"items": [p.to_dict() for p in products], "count": len(products)}


@router.get("/products/{product_id}")
def get_product(product_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    product = repos.ProductRepository(db).get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail=f"PRD-0004: unknown product {product_id!r}")
    return product.to_dict()


@router.post("/products", status_code=201)
def create_product(req: ProductCreateRequest, authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]:
    _require_admin(db, authorization)
    try:
        product = Product(
            req.product_id,
            req.name,
            category_id=req.category_id,
            subcategory_id=req.subcategory_id,
            unit=req.unit,
            sku=req.sku,
            business_line=_parse_business_line(req.business_line),
            description=req.description,
            is_active=req.is_active,
            price=req.price,
            stock=req.stock,
        )
        return repos.ProductRepository(db).add(product).to_dict()
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.patch("/products/{product_id}")
def update_product(product_id: str, req: ProductUpdateRequest, authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]:
    _require_admin(db, authorization)
    repo = repos.ProductRepository(db)
    changes = req.model_dump(exclude_unset=True)
    if changes.get("business_line") is not None:
        changes["business_line"] = _parse_business_line(changes["business_line"])
    existing = repo.get(product_id)
    if existing is None:
        raise HTTPException(status_code=404, detail=f"PS-0002: unknown product {product_id!r}")
    for field in changes:
        if not hasattr(existing, field):
            raise HTTPException(status_code=400, detail=f"PS-0003: unknown field {field!r}")
    return repo.update(product_id, **changes).to_dict()


@router.delete("/products/{product_id}")
def delete_product(product_id: str, authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]:
    _require_admin(db, authorization)
    if not repos.ProductRepository(db).remove(product_id):
        raise HTTPException(status_code=404, detail=f"PRD-0004: unknown product {product_id!r}")
    return {"deleted": True, "product_id": product_id}


# ---------------------------------------------------------------------------
# Cart (M11)
# ---------------------------------------------------------------------------
@router.post("/cart", status_code=201)
def create_cart(req: CartCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    cart = Cart(customer_id=req.customer_id)
    repos.CartRepository(db).add(cart)
    return _cart_dict(cart)


@router.get("/cart/by-customer/{customer_id}")
def get_customer_cart(customer_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    cart = repos.CartRepository(db).get_or_create(customer_id)
    return _cart_dict(cart)


@router.get("/cart/{cart_id}")
def get_cart(cart_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    cart = repos.CartRepository(db).get(cart_id)
    if cart is None:
        raise HTTPException(status_code=404, detail=f"CART-0001: unknown cart {cart_id!r}")
    return _cart_dict(cart)


@router.post("/cart/{cart_id}/items", status_code=201)
def add_cart_item(cart_id: str, req: CartItemRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    repo = repos.CartRepository(db)
    cart = repo.get(cart_id)
    if cart is None:
        raise HTTPException(status_code=404, detail=f"CART-0001: unknown cart {cart_id!r}")
    try:
        updated = repo.add_item(
            cart_id,
            product_id=req.product_id,
            quantity=req.quantity,
            rate=req.rate,
            unit=req.unit,
            name=req.name,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return _cart_dict(updated)


@router.patch("/cart/{cart_id}/items/{item_id}")
def update_cart_item(cart_id: str, item_id: str, req: CartItemUpdateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    repo = repos.CartRepository(db)
    cart = repo.get(cart_id)
    if cart is None:
        raise HTTPException(status_code=404, detail=f"CART-0001: unknown cart {cart_id!r}")
    try:
        updated = repo.set_item_quantity(cart_id, item_id, req.quantity)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    if updated is None:
        raise HTTPException(status_code=404, detail=f"CART-0002: unknown cart item {item_id!r}")
    return _cart_dict(updated)


@router.delete("/cart/{cart_id}/items/{item_id}")
def remove_cart_item(cart_id: str, item_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    repo = repos.CartRepository(db)
    cart = repo.get(cart_id)
    if cart is None:
        raise HTTPException(status_code=404, detail=f"CART-0001: unknown cart {cart_id!r}")
    updated = repo.remove_item(cart_id, item_id)
    if updated is None:
        raise HTTPException(status_code=404, detail=f"CART-0002: unknown cart item {item_id!r}")
    return _cart_dict(updated)


@router.delete("/cart/{cart_id}")
def delete_cart(cart_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    repo = repos.CartRepository(db)
    if not repo.delete(cart_id):
        raise HTTPException(status_code=404, detail=f"CART-0001: unknown cart {cart_id!r}")
    return {"deleted": True, "cart_id": cart_id}


# ---------------------------------------------------------------------------
# Customer Addresses (M04)
# ---------------------------------------------------------------------------
@router.post("/addresses", status_code=201)
def create_address(req: AddressCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        address = CustomerAddress(
            uuid.uuid4().hex,
            req.customer_id,
            req.line1,
            line2=req.line2,
            city=req.city,
            state=req.state,
            pincode=req.pincode,
            latitude=req.latitude,
            longitude=req.longitude,
            is_default=req.is_default,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return repos.CustomerAddressRepository(db).add(address).to_dict()


@router.get("/addresses")
def list_addresses(customer_id: Optional[str] = Query(None), db: Session = Depends(get_db)) -> Dict[str, Any]:
    if not customer_id:
        raise HTTPException(status_code=400, detail="ADDR-0006: customer_id is required")
    items = repos.CustomerAddressRepository(db).list_by_customer(customer_id)
    return {"items": [a.to_dict() for a in items], "count": len(items)}


@router.get("/addresses/{address_id}")
def get_address(address_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    address = repos.CustomerAddressRepository(db).get(address_id)
    if address is None:
        raise HTTPException(status_code=404, detail=f"ADDR-0005: unknown address {address_id!r}")
    return address.to_dict()


@router.patch("/addresses/{address_id}")
def update_address(address_id: str, req: AddressUpdateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    repo = repos.CustomerAddressRepository(db)
    changes = req.model_dump(exclude_unset=True)
    try:
        updated = repo.update(address_id, **changes)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    if updated is None:
        raise HTTPException(status_code=404, detail=f"ADDR-0005: unknown address {address_id!r}")
    return updated.to_dict()


@router.post("/addresses/{address_id}/default")
def set_default_address(address_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    updated = repos.CustomerAddressRepository(db).set_default(address_id)
    if updated is None:
        raise HTTPException(status_code=404, detail=f"ADDR-0005: unknown address {address_id!r}")
    return updated.to_dict()


@router.delete("/addresses/{address_id}")
def delete_address(address_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    repo = repos.CustomerAddressRepository(db)
    if not repo.remove(address_id):
        raise HTTPException(status_code=404, detail=f"ADDR-0005: unknown address {address_id!r}")
    return {"deleted": True, "address_id": address_id}


# ---------------------------------------------------------------------------
# Order Placement + My Orders (M12)
# ---------------------------------------------------------------------------
@router.post("/orders", status_code=201)
def place_order(req: OrderPlaceRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    if req.cart_id:
        cart = repos.CartRepository(db).get(req.cart_id)
        if cart is None:
            raise HTTPException(status_code=404, detail=f"CART-0001: unknown cart {req.cart_id!r}")
        items = [OrderItem(i.product_id, i.quantity, i.rate, unit=i.unit, name=i.name) for i in cart.items]
    else:
        items = [OrderItem(i.product_id, i.quantity, i.rate, unit=i.unit, name=i.name) for i in (req.items or [])]

    if not items:
        raise HTTPException(status_code=400, detail="ORD-0002: order must contain at least one item")

    try:
        payment_method = PaymentMethod.parse(req.payment_method or "cod").value
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    payment_status = "pending"
    payment_reference = None
    if payment_method == PaymentMethod.UPI.value:
        payment_reference = f"UPI-{uuid.uuid4().hex[:10].upper()}"

    delivery_address_id = req.address_id
    delivery_address_text = req.delivery_address
    if req.address_id:
        address = repos.CustomerAddressRepository(db).get(req.address_id)
        if address is None:
            raise HTTPException(status_code=404, detail=f"ADDR-0005: unknown address {req.address_id!r}")
        delivery_address_id = address.address_id
        delivery_address_text = address.full_address
    elif req.delivery_address:
        delivery_address_text = req.delivery_address.strip()

    try:
        order = Order(
            None,
            req.customer_id,
            items=items,
            business_line=_parse_business_line(req.business_line),
            payment_method=payment_method,
            payment_status=payment_status,
            payment_reference=payment_reference,
            restaurant_id=req.restaurant_id,
            delivery_address_id=delivery_address_id,
            delivery_address_text=delivery_address_text,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    repos.OrderRepository(db).add(order)
    return _order_dict(order)


@router.get("/orders")
def list_orders(customer_id: Optional[str] = Query(None, description="Filter by customer_id"), db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = repos.OrderRepository(db).list(customer_id)
    return {"items": [_order_dict(o) for o in result], "count": len(result)}


@router.get("/orders/{order_id}")
def get_order(order_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    order = repos.OrderRepository(db).get(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail=f"ORD-0003: unknown order {order_id!r}")
    return _order_dict(order)


@router.patch("/orders/{order_id}/status")
def update_order_status(order_id: str, req: OrderStatusRequest, authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]:
    _require_admin(db, authorization)
    repo = repos.OrderRepository(db)
    order = repo.get(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail=f"ORD-0003: unknown order {order_id!r}")
    try:
        if not can_transition(order.status, req.status):
            raise HTTPException(
                status_code=409,
                detail=f"ORD-0004: cannot transition {order.status} -> {req.status}",
            )
        order.set_status(req.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    repo.save(order)
    return _order_dict(order)


@router.patch("/orders/{order_id}/payment")
def update_payment_status(order_id: str, req: PaymentStatusRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    repo = repos.OrderRepository(db)
    order = repo.get(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail=f"ORD-0003: unknown order {order_id!r}")
    status = req.status.strip().lower()
    if status not in {"pending", "success", "failed"}:
        raise HTTPException(status_code=400, detail=f"PAY-0002: invalid payment status {req.status!r}")
    order.payment_status = status
    repo.save(order)
    return _order_dict(order)


# ---------------------------------------------------------------------------
# Payments (M14) — Razorpay order creation + signature verification
# ---------------------------------------------------------------------------
@router.post("/payments/razorpay/order")
def create_razorpay_order(req: RazorpayOrderRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    order = repos.OrderRepository(db).get(req.order_id)
    if order is None:
        raise HTTPException(status_code=404, detail=f"ORD-0003: unknown order {req.order_id!r}")
    amount_paise = int((order.total() * 100).to_integral_value())
    rz = _razorpay_create_order(amount_paise, req.order_id)
    payment = m.Payment(
        payment_id=f"pay_{uuid.uuid4().hex[:12]}",
        order_id=order.order_id,
        amount=order.total(),
        method=order.payment_method,
        status="pending",
        provider="razorpay",
        provider_order_id=rz["id"],
        created_at=time.time(),
    )
    repos.PaymentRepository(db).add(payment)
    order.payment_reference = rz["id"]
    repos.OrderRepository(db).save(order)
    return {
        "order_id": order.order_id,
        "amount": str(order.total()),
        "amount_paise": amount_paise,
        "razorpay_order_id": rz["id"],
        "currency": rz["currency"],
        "key": rz["key"],
        "mock": rz["mock"],
        "payment_id": payment.payment_id,
    }


@router.post("/payments/razorpay/verify")
def verify_razorpay_payment(req: RazorpayVerifyRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    order = repos.OrderRepository(db).get(req.order_id)
    if order is None:
        raise HTTPException(status_code=404, detail=f"ORD-0003: unknown order {req.order_id!r}")
    payment = repos.PaymentRepository(db).get_by_provider_order_id(req.razorpay_order_id)
    if payment is None:
        raise HTTPException(status_code=404, detail=f"PAY-0004: unknown razorpay order {req.razorpay_order_id!r}")
    if _razorpay_verify(req.razorpay_order_id, req.razorpay_payment_id, req.razorpay_signature):
        repos.PaymentRepository(db).mark_status(
            payment.payment_id, "success", provider_payment_id=req.razorpay_payment_id
        )
        order.payment_status = "success"
        order.payment_reference = req.razorpay_payment_id
        repos.OrderRepository(db).save(order)
        return {"verified": True, "order_id": order.order_id, "payment_status": "success"}
    repos.PaymentRepository(db).mark_status(payment.payment_id, "failed")
    order.payment_status = "failed"
    repos.OrderRepository(db).save(order)
    raise HTTPException(status_code=400, detail="PAY-0005: invalid razorpay signature")


# ---------------------------------------------------------------------------
# B2B Enquiries (Corporate Trading) — bulk enquiry / credit request
# ---------------------------------------------------------------------------
@router.post("/enquiries", status_code=201)
def create_enquiry(req: B2BEnquiryCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    if req.enquiry_type not in {"bulk", "credit"}:
        raise HTTPException(status_code=400, detail="ENQ-0001: enquiry_type must be 'bulk' or 'credit'")
    enquiry = m.B2BEnquiry(
        enquiry_id=f"enq_{uuid.uuid4().hex[:12]}",
        name=req.name.strip(),
        company=req.company.strip(),
        email=req.email.strip(),
        phone=req.phone.strip(),
        enquiry_type=req.enquiry_type,
        message=req.message.strip(),
        items=list(req.items or []),
        order_id=req.order_id,
        status="new",
        created_at=time.time(),
    )
    repos.B2BEnquiryRepository(db).add(enquiry)
    # Tie credit requests to their order by flipping the order to credit terms.
    if req.enquiry_type == "credit" and req.order_id:
        order = repos.OrderRepository(db).get(req.order_id)
        if order is not None:
            order.payment_method = PaymentMethod.CREDIT.value
            repos.OrderRepository(db).save(order)
    return enquiry.to_dict()


@router.get("/admin/enquiries")
def list_admin_enquiries(authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]:
    _require_admin(db, authorization)
    items = repos.B2BEnquiryRepository(db).list()
    return {"items": [e.to_dict() for e in items], "count": len(items)}


@router.patch("/admin/enquiries/{enquiry_id}")
def update_enquiry(enquiry_id: str, req: B2BEnquiryUpdateRequest, authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]:
    _require_admin(db, authorization)
    if req.status not in {"new", "reviewed", "approved", "declined"}:
        raise HTTPException(status_code=400, detail="ENQ-0002: invalid enquiry status")
    updated = repos.B2BEnquiryRepository(db).update_status(enquiry_id, req.status)
    if updated is None:
        raise HTTPException(status_code=404, detail=f"ENQ-0003: unknown enquiry {enquiry_id!r}")
    return updated.to_dict()


# ---------------------------------------------------------------------------
# Admin / Seller panel (role-protected)
# ---------------------------------------------------------------------------
@router.get("/admin/orders")
def list_admin_orders(authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]:
    _require_admin(db, authorization)
    result = repos.OrderRepository(db).list()
    return {"items": [_order_dict(o) for o in result], "count": len(result)}


# ---------------------------------------------------------------------------
# Weighing (M10)
# ---------------------------------------------------------------------------
@router.post("/weighings", status_code=201)
def record_weighing(req: WeighingRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        weighing = new_weighing(
            req.item_ref,
            req.ordered_quantity,
            req.actual_weight,
            unit=req.unit,
            scale_id=req.scale_id,
            operator=req.operator,
        )
        record = WeightRecordLog().record(req.item_ref, req.actual_weight, unit=req.unit, scale_id=req.scale_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    repo = repos.WeighingRepository(db)
    repo.add_weighing(weighing)
    repo.add_record(record)
    return _weighing_dict(weighing)


@router.get("/weighings/{item_ref}")
def list_weighings(item_ref: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    records = repos.WeighingRepository(db).records_for(item_ref)
    return {
        "item_ref": item_ref,
        "records": [_weight_record_dict(r) for r in records],
        "count": len(records),
    }


# ---------------------------------------------------------------------------
# Billing / Bill (M13)
# ---------------------------------------------------------------------------
@router.post("/bills", status_code=201)
def create_bill(req: BillCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    bill = Bill(customer_id=req.customer_id)
    try:
        for item in req.items:
            bill.add_item(
                InvoiceItem(
                    item.product_id,
                    item.description,
                    item.quantity,
                    item.rate,
                    tax_rate=item.tax_rate,
                )
            )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    summary = BillingEngine().compute(bill, discount_percent=req.discount_percent, interstate=req.interstate)
    bill.discount = summary.discount
    bill.tax = summary.tax_breakdown.total_tax
    repos.BillRepository(db).add(bill)
    return _bill_dict(bill, summary)


@router.get("/bills/{bill_id}")
def get_bill(bill_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    bill = repos.BillRepository(db).get(bill_id)
    if bill is None:
        raise HTTPException(status_code=404, detail=f"BILL-0001: unknown bill {bill_id!r}")
    return _bill_dict(bill)


# Register the versioned core router after all its routes are declared.
app.include_router(router)
