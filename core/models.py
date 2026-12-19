"""M01 Core Kernel — SQLAlchemy ORM models.

Purpose
-------
Declarative ORM models that map the platform's persistent entities (M03
identity, M04 customer, M05 catalog, M10 weighing, M11 cart, M12 order, M13
billing) onto Supabase PostgreSQL tables. Every model mirrors its domain
value object's public shape and exposes a ``to_dict()`` so API responses stay
compatible with the in-memory implementation.

Boundary
--------
* Persistence schema only. Business rules remain in the domain modules.
* All Decimal money/weight fields use ``Numeric`` (never ``float``).
* Timestamps are stored as epoch-second ``Float`` to match the domain
  ``time.time()`` convention.

Code → tests/core/test_database.py · 🔒 locked (M01).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List, Optional

from sqlalchemy import (
    JSON,
    Boolean,
    Column,
    Float,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from core.database import Base


def _dec(value: Any) -> str:
    """Render a Decimal as the domain layer does (``str``)."""
    if value is None:
        return "0"
    return str(Decimal(str(value)))


def _money(value: Any) -> str:
    """Render a money amount quantized to two decimals."""
    if value is None:
        return "0.00"
    return str(Decimal(str(value)).quantize(Decimal("0.01")))


class User(Base):
    """M03 — persisted user identity."""

    __tablename__ = "users"

    user_id = Column(String(64), primary_key=True)
    username = Column(String(255), nullable=False, unique=True, index=True)
    email = Column(String(255), nullable=True)
    phone = Column(String(32), nullable=True, index=True)
    customer_id = Column(String(64), nullable=True, index=True)
    hashed_password = Column(String(255), nullable=True)
    status = Column(String(32), nullable=False, default="active")
    roles = Column(JSON, nullable=False, default=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "phone": self.phone,
            "customer_id": self.customer_id,
            "status": self.status,
            "roles": sorted(self.roles or []),
        }


class UserSession(Base):
    """M03 — authenticated session."""

    __tablename__ = "user_sessions"

    session_id = Column(String(64), primary_key=True)
    user_id = Column(String(64), ForeignKey("users.user_id"), nullable=False, index=True)
    token = Column(String(255), nullable=True)
    created_at = Column(Float, nullable=False, default=0.0)
    expires_at = Column(Float, nullable=True)
    revoked = Column(Boolean, nullable=False, default=False)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "session_id": self.session_id,
            "user_id": self.user_id,
            "created_at": self.created_at,
            "expires_at": self.expires_at,
            "revoked": self.revoked,
        }


class Customer(Base):
    """M04 — persisted customer record."""

    __tablename__ = "customers"

    customer_id = Column(String(64), primary_key=True)
    name = Column(String(255), nullable=False)
    phone = Column(String(32), nullable=True, index=True)
    email = Column(String(255), nullable=True)
    segment = Column(String(32), nullable=False, default="household")
    status = Column(String(32), nullable=False, default="active")
    notes = Column(Text, nullable=True)
    created_at = Column(Float, nullable=False, default=0.0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "segment": self.segment,
            "status": self.status,
            "notes": self.notes,
        }


class CustomerAddress(Base):
    """M04 — persisted customer delivery address."""

    __tablename__ = "customer_addresses"

    address_id = Column(String(64), primary_key=True)
    customer_id = Column(String(64), nullable=False, index=True)
    line1 = Column(String(255), nullable=False)
    line2 = Column(String(255), nullable=False, default="")
    city = Column(String(255), nullable=False, default="")
    state = Column(String(255), nullable=False, default="")
    pincode = Column(String(16), nullable=False, default="")
    latitude = Column(Numeric(20, 8), nullable=True)
    longitude = Column(Numeric(20, 8), nullable=True)
    is_default = Column(Boolean, nullable=False, default=False)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "address_id": self.address_id,
            "customer_id": self.customer_id,
            "line1": self.line1,
            "line2": self.line2,
            "city": self.city,
            "state": self.state,
            "pincode": self.pincode,
            "latitude": str(self.latitude) if self.latitude is not None else None,
            "longitude": str(self.longitude) if self.longitude is not None else None,
            "is_default": self.is_default,
        }


class Product(Base):
    """M05 — persisted product catalog entry."""

    __tablename__ = "products"

    product_id = Column(String(64), primary_key=True)
    name = Column(String(255), nullable=False)
    category_id = Column(String(64), nullable=True, index=True)
    subcategory_id = Column(String(64), nullable=True)
    unit = Column(String(32), nullable=False, default="piece")
    sku = Column(String(64), nullable=True, index=True)
    business_line = Column(String(32), nullable=True, index=True)
    description = Column(Text, nullable=False, default="")
    is_active = Column(Boolean, nullable=False, default=True)
    price = Column(Numeric(12, 2), nullable=True)
    stock = Column(Integer, nullable=True)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product_id": self.product_id,
            "name": self.name,
            "category_id": self.category_id,
            "subcategory_id": self.subcategory_id,
            "unit": self.unit,
            "sku": self.sku,
            "business_line": self.business_line,
            "description": self.description,
            "is_active": self.is_active,
            "price": str(self.price) if self.price is not None else None,
            "stock": self.stock,
        }


class Cart(Base):
    """M11 — persisted shopping cart."""

    __tablename__ = "carts"

    cart_id = Column(String(64), primary_key=True)
    customer_id = Column(String(64), nullable=True, index=True)

    items = relationship(
        "CartItem",
        back_populates="cart",
        cascade="all, delete-orphan",
        order_by="CartItem.item_id",
    )

    def total(self) -> Decimal:
        return sum((item.amount for item in self.items), Decimal("0")).quantize(
            Decimal("0.01")
        )

    @property
    def item_count(self) -> int:
        return len(self.items)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "cart_id": self.cart_id,
            "customer_id": self.customer_id,
            "total": str(self.total()),
            "item_count": self.item_count,
        }


class CartItem(Base):
    """M11 — persisted cart line item."""

    __tablename__ = "cart_items"

    item_id = Column(String(64), primary_key=True)
    cart_id = Column(String(64), ForeignKey("carts.cart_id"), nullable=False, index=True)
    product_id = Column(String(64), nullable=False)
    name = Column(String(255), nullable=True)
    quantity = Column(Numeric(20, 4), nullable=False, default=0)
    rate = Column(Numeric(20, 4), nullable=False, default=0)
    unit = Column(String(32), nullable=False, default="piece")
    amount = Column(Numeric(20, 2), nullable=False, default=0)

    cart = relationship("Cart", back_populates="items")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "item_id": self.item_id,
            "product_id": self.product_id,
            "name": self.name,
            "quantity": _dec(self.quantity),
            "rate": _dec(self.rate),
            "amount": _money(self.amount),
        }


class Order(Base):
    """M12 — persisted order."""

    __tablename__ = "orders"

    order_id = Column(String(64), primary_key=True)
    customer_id = Column(String(64), nullable=False, index=True)
    status = Column(String(32), nullable=False, default="draft")
    business_line = Column(String(32), nullable=True)
    payment_method = Column(String(32), nullable=False, default="cod")
    payment_status = Column(String(32), nullable=False, default="pending")
    payment_reference = Column(String(255), nullable=True)
    restaurant_id = Column(String(64), nullable=True, index=True)
    delivery_address_id = Column(String(64), nullable=True)
    delivery_address_text = Column(Text, nullable=True)
    created_at = Column(Float, nullable=False, default=0.0)

    items = relationship(
        "OrderItem",
        back_populates="order",
        cascade="all, delete-orphan",
        order_by="OrderItem.item_id",
    )

    def total(self) -> Decimal:
        return sum((item.amount for item in self.items), Decimal("0")).quantize(
            Decimal("0.01")
        )

    @property
    def item_count(self) -> int:
        return len(self.items)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "status": self.status,
            "business_line": self.business_line,
            "payment_method": self.payment_method,
            "payment_status": self.payment_status,
            "payment_reference": self.payment_reference,
            "restaurant_id": self.restaurant_id,
            "delivery_address_id": self.delivery_address_id,
            "delivery_address_text": self.delivery_address_text,
            "total": str(self.total()),
            "item_count": self.item_count,
            "created_at": self.created_at,
        }


class OrderItem(Base):
    """M12 — persisted order line item."""

    __tablename__ = "order_items"

    item_id = Column(String(64), primary_key=True)
    order_id = Column(String(64), ForeignKey("orders.order_id"), nullable=False, index=True)
    product_id = Column(String(64), nullable=False)
    name = Column(String(255), nullable=True)
    quantity = Column(Numeric(20, 4), nullable=False, default=0)
    rate = Column(Numeric(20, 4), nullable=False, default=0)
    unit = Column(String(32), nullable=False, default="piece")
    amount = Column(Numeric(20, 2), nullable=False, default=0)

    order = relationship("Order", back_populates="items")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "item_id": self.item_id,
            "product_id": self.product_id,
            "name": self.name,
            "quantity": _dec(self.quantity),
            "rate": _dec(self.rate),
            "amount": _money(self.amount),
        }


class Payment(Base):
    """M14 — persisted payment record (COD / Razorpay / credit)."""

    __tablename__ = "payments"

    payment_id = Column(String(64), primary_key=True)
    order_id = Column(String(64), nullable=True, index=True)
    amount = Column(Numeric(20, 2), nullable=False, default=0)
    method = Column(String(32), nullable=False, default="cod")
    status = Column(String(32), nullable=False, default="pending")
    provider = Column(String(32), nullable=False, default="mock")
    provider_order_id = Column(String(255), nullable=True, index=True)
    provider_payment_id = Column(String(255), nullable=True)
    created_at = Column(Float, nullable=False, default=0.0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "payment_id": self.payment_id,
            "order_id": self.order_id,
            "amount": _money(self.amount),
            "method": self.method,
            "status": self.status,
            "provider": self.provider,
            "provider_order_id": self.provider_order_id,
            "provider_payment_id": self.provider_payment_id,
            "created_at": self.created_at,
        }


class B2BEnquiry(Base):
    """M04/M12 — persisted Corporate Trading bulk enquiry / credit request."""

    __tablename__ = "b2b_enquiries"

    enquiry_id = Column(String(64), primary_key=True)
    name = Column(String(255), nullable=False)
    company = Column(String(255), nullable=False, default="")
    email = Column(String(255), nullable=False, default="")
    phone = Column(String(32), nullable=False, default="")
    enquiry_type = Column(String(16), nullable=False, default="bulk")  # bulk | credit
    message = Column(Text, nullable=False, default="")
    items = Column(JSON, nullable=False, default=list)
    order_id = Column(String(64), nullable=True, index=True)
    status = Column(String(16), nullable=False, default="new")
    created_at = Column(Float, nullable=False, default=0.0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "enquiry_id": self.enquiry_id,
            "name": self.name,
            "company": self.company,
            "email": self.email,
            "phone": self.phone,
            "enquiry_type": self.enquiry_type,
            "message": self.message,
            "items": self.items or [],
            "order_id": self.order_id,
            "status": self.status,
            "created_at": self.created_at,
        }


class Weighing(Base):
    """M10 — persisted weighing event (ordered vs actual weight)."""

    __tablename__ = "weighings"

    weighing_id = Column(String(64), primary_key=True)
    item_ref = Column(String(255), nullable=False, index=True)
    ordered_quantity = Column(Numeric(20, 4), nullable=False, default=0)
    actual_weight = Column(Numeric(20, 4), nullable=False, default=0)
    unit = Column(String(32), nullable=False, default="kg")
    scale_id = Column(String(64), nullable=True)
    operator = Column(String(255), nullable=True)
    weighed_at = Column(Float, nullable=False, default=0.0)

    @property
    def variance(self) -> Decimal:
        return Decimal(str(self.actual_weight)) - Decimal(str(self.ordered_quantity))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "weighing_id": self.weighing_id,
            "item_ref": self.item_ref,
            "ordered_quantity": _dec(self.ordered_quantity),
            "actual_weight": _dec(self.actual_weight),
            "unit": self.unit,
            "variance": _dec(self.variance),
        }


class WeightRecord(Base):
    """M10 — persisted weight reading log entry."""

    __tablename__ = "weighing_records"

    record_id = Column(String(64), primary_key=True)
    item_ref = Column(String(255), nullable=False, index=True)
    weight = Column(Numeric(20, 4), nullable=False, default=0)
    unit = Column(String(32), nullable=False, default="kg")
    scale_id = Column(String(64), nullable=True)
    recorded_at = Column(Float, nullable=False, default=0.0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "record_id": self.record_id,
            "item_ref": self.item_ref,
            "weight": _dec(self.weight),
            "unit": self.unit,
            "scale_id": self.scale_id,
            "recorded_at": self.recorded_at,
        }


class Bill(Base):
    """M13 — persisted bill/invoice."""

    __tablename__ = "bills"

    bill_id = Column(String(64), primary_key=True)
    customer_id = Column(String(64), nullable=True, index=True)
    discount = Column(Numeric(20, 2), nullable=False, default=0)
    tax = Column(Numeric(20, 2), nullable=False, default=0)

    items = relationship(
        "InvoiceItem",
        back_populates="bill",
        cascade="all, delete-orphan",
        order_by="InvoiceItem.id",
    )

    def subtotal(self) -> Decimal:
        return sum((item.amount for item in self.items), Decimal("0")).quantize(
            Decimal("0.01")
        )

    def grand_total(self) -> Decimal:
        return (
            self.subtotal() - Decimal(str(self.discount)) + Decimal(str(self.tax))
        ).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "bill_id": self.bill_id,
            "customer_id": self.customer_id,
            "subtotal": _money(self.subtotal()),
            "discount": _money(self.discount),
            "tax": _money(self.tax),
            "grand_total": _money(self.grand_total()),
        }


class InvoiceItem(Base):
    """M13 — persisted invoice line item."""

    __tablename__ = "invoice_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    bill_id = Column(String(64), ForeignKey("bills.bill_id"), nullable=False, index=True)
    product_id = Column(String(64), nullable=False)
    description = Column(String(255), nullable=False, default="")
    quantity = Column(Numeric(20, 4), nullable=False, default=0)
    rate = Column(Numeric(20, 4), nullable=False, default=0)
    tax_rate = Column(Numeric(10, 4), nullable=False, default=0)
    amount = Column(Numeric(20, 2), nullable=False, default=0)
    tax_amount = Column(Numeric(20, 2), nullable=False, default=0)

    bill = relationship("Bill", back_populates="items")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product_id": self.product_id,
            "description": self.description,
            "quantity": _dec(self.quantity),
            "rate": _dec(self.rate),
            "amount": _money(self.amount),
            "tax_amount": _money(self.tax_amount),
        }


class Franchise(Base):
    """M61 — persisted franchisee registration record."""

    __tablename__ = "franchises"

    franchise_id = Column(String(64), primary_key=True)
    name = Column(String(255), nullable=True)
    status = Column(String(32), nullable=False, default="active")
    created_at = Column(Float, nullable=False, default=0.0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "franchise_id": self.franchise_id,
            "name": self.name,
            "status": self.status,
            "created_at": self.created_at,
        }


class FranchiseLedgerEntry(Base):
    """M61 — persisted franchisee income/expense ledger entry."""

    __tablename__ = "franchise_ledger_entries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    franchise_id = Column(String(64), nullable=False, index=True)
    entry_type = Column(String(16), nullable=False, index=True)  # income | expense
    amount = Column(Numeric(20, 2), nullable=False, default=0)
    business_line = Column(String(32), nullable=False, default="veg")
    category = Column(String(32), nullable=True)
    reference = Column(String(255), nullable=True)
    created_at = Column(Float, nullable=False, default=0.0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "franchise_id": self.franchise_id,
            "entry_type": self.entry_type,
            "amount": _money(self.amount),
            "business_line": self.business_line,
            "category": self.category,
            "reference": self.reference,
            "created_at": self.created_at,
        }


class FranchiseSettlement(Base):
    """M61 — persisted franchise settlement log."""

    __tablename__ = "franchise_settlements"

    settlement_id = Column(String(64), primary_key=True)
    franchise_id = Column(String(64), nullable=False, index=True)
    period = Column(String(64), nullable=False, default="")
    revenue = Column(Numeric(20, 2), nullable=False, default=0)
    expenses = Column(Numeric(20, 2), nullable=False, default=0)
    franchisee_advance = Column(Numeric(20, 2), nullable=False, default=0)
    franchisee_share = Column(Numeric(20, 2), nullable=True)
    head_office_share = Column(Numeric(20, 2), nullable=True)
    status = Column(String(16), nullable=False, default="draft")
    created_at = Column(Float, nullable=False, default=0.0)

    @property
    def gross_profit(self) -> Decimal:
        return Decimal(str(self.revenue or 0)) - Decimal(str(self.expenses or 0))

    @property
    def net_payable_to_franchisee(self) -> Optional[Decimal]:
        if self.franchisee_share is None:
            return None
        return (
            Decimal(str(self.franchisee_share)) - Decimal(str(self.franchisee_advance or 0))
        ).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        net = self.net_payable_to_franchisee
        return {
            "settlement_id": self.settlement_id,
            "franchise_id": self.franchise_id,
            "period": self.period,
            "revenue": _money(self.revenue),
            "expenses": _money(self.expenses),
            "gross_profit": _money(self.gross_profit),
            "franchisee_advance": _money(self.franchisee_advance),
            "franchisee_share": _money(self.franchisee_share) if self.franchisee_share is not None else None,
            "head_office_share": _money(self.head_office_share) if self.head_office_share is not None else None,
            "net_payable_to_franchisee": _money(net) if net is not None else None,
            "status": self.status,
            "created_at": self.created_at,
        }


class ServiceArea(Base):
    """M62 — persisted geographic service area (pincodes + cities)."""

    __tablename__ = "service_areas"

    area_id = Column(String(64), primary_key=True)
    name = Column(String(255), nullable=False)
    pincodes = Column(JSON, nullable=False, default=list)
    cities = Column(JSON, nullable=False, default=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "area_id": self.area_id,
            "name": self.name,
            "pincodes": list(self.pincodes or []),
            "cities": list(self.cities or []),
        }


class DeliveryZone(Base):
    """M62 — persisted delivery zone with coverage radius + SLA."""

    __tablename__ = "delivery_zones"

    zone_id = Column(String(64), primary_key=True)
    branch_code = Column(String(64), nullable=False, index=True)
    service_area_id = Column(String(64), nullable=False, index=True)
    radius_km = Column(Numeric(20, 4), nullable=False, default=0)
    sla_days = Column(Integer, nullable=False, default=1)
    is_active = Column(Boolean, nullable=False, default=True)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "zone_id": self.zone_id,
            "branch_code": self.branch_code,
            "service_area_id": self.service_area_id,
            "radius_km": _dec(self.radius_km),
            "sla_days": self.sla_days,
            "is_active": self.is_active,
        }


class BranchMetric(Base):
    """M63 — persisted per-branch performance metric."""

    __tablename__ = "branch_metrics"

    id = Column(Integer, primary_key=True, autoincrement=True)
    branch_code = Column(String(64), nullable=False, index=True)
    name = Column(String(64), nullable=False)
    value = Column(Numeric(20, 4), nullable=False, default=0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "branch_code": self.branch_code,
            "name": self.name,
            "value": _dec(self.value),
        }


class AnalyticsEntry(Base):
    """M63 — persisted consolidated income/expense entry."""

    __tablename__ = "analytics_entries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    entry_type = Column(String(16), nullable=False, index=True)  # income | expense
    amount = Column(Numeric(20, 2), nullable=False, default=0)
    business_line = Column(String(32), nullable=False, default="veg")
    category = Column(String(32), nullable=True)
    reference = Column(String(255), nullable=True)
    created_at = Column(Float, nullable=False, default=0.0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "entry_type": self.entry_type,
            "amount": _money(self.amount),
            "business_line": self.business_line,
            "category": self.category,
            "reference": self.reference,
            "created_at": self.created_at,
        }


class Policy(Base):
    """M64 — persisted governance policy document."""

    __tablename__ = "governance_policies"

    policy_id = Column(String(64), primary_key=True)
    title = Column(String(255), nullable=False)
    category = Column(String(32), nullable=False, default="operations")
    version = Column(String(32), nullable=False, default="1.0")
    content = Column(Text, nullable=False, default="")
    status = Column(String(32), nullable=False, default="draft")
    mandatory = Column(Boolean, nullable=False, default=False)
    owner = Column(String(64), nullable=True)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "policy_id": self.policy_id,
            "title": self.title,
            "category": self.category,
            "version": self.version,
            "content": self.content,
            "status": self.status,
            "mandatory": self.mandatory,
            "owner": self.owner,
        }


class ComplianceControl(Base):
    """M64 — persisted compliance control tied to a policy."""

    __tablename__ = "compliance_controls"

    control_id = Column(String(64), primary_key=True)
    policy_id = Column(String(64), nullable=False, index=True)
    description = Column(Text, nullable=False)
    severity = Column(String(16), nullable=False, default="medium")
    frequency = Column(String(16), nullable=False, default="monthly")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "control_id": self.control_id,
            "policy_id": self.policy_id,
            "description": self.description,
            "severity": self.severity,
            "frequency": self.frequency,
        }


class ComplianceResult(Base):
    """M64 — persisted compliance check result (scorecard row)."""

    __tablename__ = "compliance_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    franchise_id = Column(String(64), nullable=False, index=True)
    control_id = Column(String(64), nullable=False)
    passed = Column(Boolean, nullable=False)
    notes = Column(Text, nullable=False, default="")
    at = Column(String(64), nullable=False, default="")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "franchise_id": self.franchise_id,
            "control_id": self.control_id,
            "passed": self.passed,
            "notes": self.notes,
            "at": self.at,
        }


class GovernanceAuditLog(Base):
    """M64 — persisted governance audit trail entry."""

    __tablename__ = "governance_audit_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    actor = Column(String(64), nullable=False)
    action = Column(String(64), nullable=False, index=True)
    target = Column(String(64), nullable=True)
    details = Column(JSON, nullable=False, default=dict)
    created_at = Column(Float, nullable=False, default=0.0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "actor": self.actor,
            "action": self.action,
            "target": self.target,
            "details": self.details or {},
            "created_at": self.created_at,
        }


class Restaurant(Base):
    """M65 — persisted restaurant outlet."""

    __tablename__ = "restaurants"

    restaurant_id = Column(String(64), primary_key=True)
    name = Column(String(255), nullable=False)
    area = Column(String(255), nullable=True)
    is_open = Column(Boolean, nullable=False, default=True)
    prep_time_mins = Column(Integer, nullable=False, default=0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "restaurant_id": self.restaurant_id,
            "name": self.name,
            "area": self.area,
            "is_open": self.is_open,
            "prep_time_mins": self.prep_time_mins,
        }


class MenuItem(Base):
    """M65 — persisted restaurant menu item."""

    __tablename__ = "menu_items"

    item_id = Column(String(64), primary_key=True)
    restaurant_id = Column(String(64), ForeignKey("restaurants.restaurant_id"), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    price = Column(Numeric(20, 2), nullable=False, default=0)
    category = Column(String(64), nullable=True)
    is_veg = Column(Boolean, nullable=False, default=True)
    is_available = Column(Boolean, nullable=False, default=True)
    position = Column(Integer, nullable=False, default=0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "item_id": self.item_id,
            "restaurant_id": self.restaurant_id,
            "name": self.name,
            "price": _money(self.price),
            "category": self.category,
            "is_veg": self.is_veg,
            "is_available": self.is_available,
        }


class KitchenOrder(Base):
    """M65 — persisted kitchen order ticket (KOT)."""

    __tablename__ = "kitchen_orders"

    kot_id = Column(String(64), primary_key=True)
    restaurant_id = Column(String(64), ForeignKey("restaurants.restaurant_id"), nullable=False, index=True)
    status = Column(String(32), nullable=False, default="new")
    items = Column(JSON, nullable=False, default=list)
    created_at = Column(Float, nullable=False, default=0.0)

    @property
    def is_active(self) -> bool:
        return self.status != "delivered"

    @property
    def item_count(self) -> int:
        return len(self.items or [])

    def to_dict(self) -> Dict[str, Any]:
        return {
            "kot_id": self.kot_id,
            "restaurant_id": self.restaurant_id,
            "status": self.status,
            "is_active": self.is_active,
            "items": self.items or [],
            "item_count": self.item_count,
            "created_at": self.created_at,
        }


# Convenience export used by ``core.repositories`` and ``main``.
ALL_MODELS: List[type] = [
    User,
    UserSession,
    Customer,
    CustomerAddress,
    Product,
    Cart,
    CartItem,
    Order,
    OrderItem,
    Payment,
    B2BEnquiry,
    Weighing,
    WeightRecord,
    Bill,
    InvoiceItem,
    Franchise,
    FranchiseLedgerEntry,
    FranchiseSettlement,
    ServiceArea,
    DeliveryZone,
    BranchMetric,
    AnalyticsEntry,
    Policy,
    ComplianceControl,
    ComplianceResult,
    GovernanceAuditLog,
    Restaurant,
    MenuItem,
    KitchenOrder,
]


