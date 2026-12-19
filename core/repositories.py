"""M01 Core Kernel — SQLAlchemy repositories.

Purpose
-------
Database-backed repositories for the persistent entities. They replace the
in-memory dictionaries used by the FastAPI entrypoint with Supabase
PostgreSQL tables. Each repository accepts/returns the *domain* value objects
from the business modules, so validation and business rules stay in the
domain layer and the API layer keeps working with the same object shapes.

Boundary
--------
* Persistence + mapping only. No business logic.

Code → tests/core/test_database.py · 🔒 locked (M01).
"""

from __future__ import annotations

import time
import uuid
from decimal import Decimal
from typing import Dict, List, Optional

from sqlalchemy.orm import Session

from core import models as m
from modules.m03_identity.user import User
from modules.m03_identity.user_session import UserSession
from modules.m04_customer.customer import Customer
from modules.m04_customer.customer_address import CustomerAddress
from modules.m05_catalog.product import Product
from modules.m10_weighing.weighing import Weighing
from modules.m10_weighing.weight_record import WeightRecord
from modules.m11_cart.cart import Cart
from modules.m11_cart.cart_item import CartItem
from modules.m12_order.order import Order
from modules.m12_order.order_item import OrderItem
from modules.m12_order.order_status import OrderStatus
from modules.m13_billing.bill import Bill
from modules.m13_billing.invoice_item import InvoiceItem
from modules.m65_restaurant.kitchen_order import KitchenOrder
from modules.m65_restaurant.menu_item import MenuItem
from modules.m65_restaurant.restaurant import Restaurant


# ---------------------------------------------------------------------------
# ORM -> domain mappers
# ---------------------------------------------------------------------------
def _user_to_domain(row: m.User) -> User:
    user = User(
        row.user_id,
        row.username,
        email=row.email,
        phone=row.phone,
        customer_id=row.customer_id,
        hashed_password=row.hashed_password,
        status=row.status,
        roles=row.roles or [],
    )
    return user


def _session_to_domain(row: m.UserSession) -> UserSession:
    sess = UserSession(
        row.session_id,
        row.user_id,
        token=row.token,
        created_at=row.created_at,
        expires_at=row.expires_at,
    )
    sess.revoked = bool(row.revoked)
    return sess


def _customer_to_domain(row: m.Customer) -> Customer:
    return Customer(
        row.customer_id,
        row.name,
        phone=row.phone,
        email=row.email,
        segment=row.segment,
        status=row.status,
        notes=row.notes,
    )


def _address_to_domain(row: m.CustomerAddress) -> CustomerAddress:
    return CustomerAddress(
        row.address_id,
        row.customer_id,
        row.line1,
        line2=row.line2 or "",
        city=row.city or "",
        state=row.state or "",
        pincode=row.pincode or "",
        latitude=row.latitude,
        longitude=row.longitude,
        is_default=bool(row.is_default),
    )


def _product_to_domain(row: m.Product) -> Product:
    return Product(
        row.product_id,
        row.name,
        category_id=row.category_id,
        subcategory_id=row.subcategory_id,
        unit=row.unit,
        sku=row.sku,
        business_line=row.business_line,
        description=row.description,
        is_active=row.is_active,
        price=row.price,
        stock=row.stock,
    )


def _cart_to_domain(row: m.Cart) -> Cart:
    cart = Cart(cart_id=row.cart_id, customer_id=row.customer_id)
    cart.items = [
        CartItem(
            it.product_id,
            it.quantity,
            it.rate,
            item_id=it.item_id,
            unit=it.unit,
            name=it.name,
        )
        for it in row.items
    ]
    return cart


def _order_to_domain(row: m.Order) -> Order:
    items = [
        OrderItem(
            it.product_id,
            it.quantity,
            it.rate,
            item_id=it.item_id,
            unit=it.unit,
            name=it.name,
        )
        for it in row.items
        if it.product_id
    ]
    # Tolerate legacy/unknown statuses (e.g. a value that predates the current
    # OrderStatus enum) instead of raising and turning the listing into a 500.
    parsed_status = OrderStatus.from_value(row.status)
    return Order(
        row.order_id,
        row.customer_id or "cust_unknown",
        items=items,
        status=parsed_status.value if parsed_status else "draft",
        business_line=row.business_line,
        payment_method=row.payment_method or "cod",
        payment_status=row.payment_status or "pending",
        payment_reference=row.payment_reference,
        restaurant_id=row.restaurant_id,
        delivery_address_id=row.delivery_address_id,
        delivery_address_text=row.delivery_address_text,
        created_at=row.created_at,
    )


def _bill_to_domain(row: m.Bill) -> Bill:
    bill = Bill(bill_id=row.bill_id, customer_id=row.customer_id)
    bill.items = [
        InvoiceItem(
            it.product_id,
            it.description,
            it.quantity,
            it.rate,
            tax_rate=it.tax_rate,
        )
        for it in row.items
    ]
    bill.discount = Decimal(str(row.discount))
    bill.tax = Decimal(str(row.tax))
    return bill


def _weighing_to_domain(row: m.Weighing) -> Weighing:
    return Weighing(
        weighing_id=row.weighing_id,
        item_ref=row.item_ref,
        ordered_quantity=Decimal(str(row.ordered_quantity)),
        actual_weight=Decimal(str(row.actual_weight)),
        unit=row.unit,
        scale_id=row.scale_id,
        operator=row.operator,
        weighed_at=row.weighed_at,
    )


def _weight_record_to_domain(row: m.WeightRecord) -> WeightRecord:
    return WeightRecord(
        record_id=row.record_id,
        item_ref=row.item_ref,
        weight=Decimal(str(row.weight)),
        unit=row.unit,
        scale_id=row.scale_id,
        recorded_at=row.recorded_at,
    )


def _restaurant_to_domain(row: m.Restaurant) -> Restaurant:
    return Restaurant(
        row.restaurant_id,
        row.name,
        area=row.area,
        is_open=row.is_open,
        prep_time_mins=row.prep_time_mins,
    )


def _menu_item_to_domain(row: m.MenuItem) -> MenuItem:
    return MenuItem(
        row.item_id,
        row.restaurant_id,
        row.name,
        row.price,
        category=row.category,
        is_veg=row.is_veg,
        is_available=row.is_available,
        position=row.position,
    )


def _kitchen_order_to_domain(row: m.KitchenOrder) -> KitchenOrder:
    kot = KitchenOrder(row.kot_id, row.restaurant_id, status=row.status, created_at=row.created_at)
    for item in row.items or []:
        kot.add_item(item)
    return kot


# ---------------------------------------------------------------------------
# M03 Identity — User
# ---------------------------------------------------------------------------
class UserRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, user: User) -> User:
        self.session.add(
            m.User(
                user_id=user.user_id,
                username=user.username,
                email=user.email,
                phone=user.phone,
                customer_id=user.customer_id,
                hashed_password=user.hashed_password,
                status=user.status,
                roles=list(user.roles),
            )
        )
        self.session.commit()
        return user

    def get(self, user_id: str) -> Optional[User]:
        row = self.session.get(m.User, user_id)
        return _user_to_domain(row) if row else None

    def find_by_username(self, username: str) -> Optional[User]:
        row = self.session.query(m.User).filter(m.User.username == username).first()
        return _user_to_domain(row) if row else None

    def find_by_email(self, email: str) -> Optional[User]:
        row = self.session.query(m.User).filter(m.User.email == email).first()
        return _user_to_domain(row) if row else None

    def find_by_phone(self, phone: str) -> Optional[User]:
        row = self.session.query(m.User).filter(m.User.phone == phone).first()
        return _user_to_domain(row) if row else None

    def all(self) -> List[User]:
        return [_user_to_domain(r) for r in self.session.query(m.User).all()]

    def count(self) -> int:
        return self.session.query(m.User).count()


# ---------------------------------------------------------------------------
# M03 Identity — Session
# ---------------------------------------------------------------------------
class SessionRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, sess: UserSession) -> UserSession:
        self.session.add(
            m.UserSession(
                session_id=sess.session_id,
                user_id=sess.user_id,
                token=sess.token,
                created_at=sess.created_at,
                expires_at=sess.expires_at,
                revoked=sess.revoked,
            )
        )
        self.session.commit()
        return sess

    def get(self, session_id: str) -> Optional[UserSession]:
        row = self.session.get(m.UserSession, session_id)
        return _session_to_domain(row) if row else None

    def save(self, sess: UserSession) -> UserSession:
        row = self.session.get(m.UserSession, sess.session_id)
        if row is not None:
            row.revoked = sess.revoked
            self.session.commit()
        return sess


# ---------------------------------------------------------------------------
# M04 Customer
# ---------------------------------------------------------------------------
class CustomerRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, customer: Customer) -> Customer:
        self.session.add(
            m.Customer(
                customer_id=customer.customer_id,
                name=customer.name,
                phone=customer.phone,
                email=customer.email,
                segment=customer.segment,
                status=customer.status,
                notes=customer.notes,
                created_at=customer.created_at,
            )
        )
        self.session.commit()
        return customer

    def get(self, customer_id: str) -> Optional[Customer]:
        row = self.session.get(m.Customer, customer_id)
        return _customer_to_domain(row) if row else None

    def remove(self, customer_id: str) -> bool:
        row = self.session.get(m.Customer, customer_id)
        if row is None:
            return False
        self.session.delete(row)
        self.session.commit()
        return True

    def all(self) -> List[Customer]:
        return [_customer_to_domain(r) for r in self.session.query(m.Customer).all()]

    def find_by_phone(self, phone: str) -> Optional[Customer]:
        row = self.session.query(m.Customer).filter(m.Customer.phone == phone).first()
        return _customer_to_domain(row) if row else None

    def find_by_segment(self, segment: str) -> List[Customer]:
        rows = self.session.query(m.Customer).filter(m.Customer.segment == segment).all()
        return [_customer_to_domain(r) for r in rows]

    def find_by_name(self, name_substring: str) -> List[Customer]:
        needle = f"%{name_substring.strip().lower()}%"
        rows = self.session.query(m.Customer).filter(m.Customer.name.ilike(needle)).all()
        return [_customer_to_domain(r) for r in rows]

    def __len__(self) -> int:
        return self.session.query(m.Customer).count()


# ---------------------------------------------------------------------------
# M04 Customer — Address
# ---------------------------------------------------------------------------
class CustomerAddressRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, address: CustomerAddress) -> CustomerAddress:
        if address.is_default:
            self._clear_default(address.customer_id)
        self.session.add(
            m.CustomerAddress(
                address_id=address.address_id,
                customer_id=address.customer_id,
                line1=address.line1,
                line2=address.line2,
                city=address.city,
                state=address.state,
                pincode=address.pincode,
                latitude=address.latitude,
                longitude=address.longitude,
                is_default=address.is_default,
            )
        )
        self.session.commit()
        return address

    def get(self, address_id: str) -> Optional[CustomerAddress]:
        row = self.session.get(m.CustomerAddress, address_id)
        return _address_to_domain(row) if row else None

    def list_by_customer(self, customer_id: str) -> List[CustomerAddress]:
        rows = (
            self.session.query(m.CustomerAddress)
            .filter(m.CustomerAddress.customer_id == customer_id)
            .order_by(m.CustomerAddress.is_default.desc(), m.CustomerAddress.address_id)
            .all()
        )
        return [_address_to_domain(r) for r in rows]

    def update(self, address_id: str, **changes: object) -> Optional[CustomerAddress]:
        row = self.session.get(m.CustomerAddress, address_id)
        if row is None:
            return None
        if changes.get("is_default") is True:
            self._clear_default(row.customer_id, exclude=address_id)
        for field, value in changes.items():
            if hasattr(row, field):
                setattr(row, field, value)
        self.session.commit()
        self.session.refresh(row)
        return _address_to_domain(row)

    def set_default(self, address_id: str) -> Optional[CustomerAddress]:
        row = self.session.get(m.CustomerAddress, address_id)
        if row is None:
            return None
        self._clear_default(row.customer_id, exclude=address_id)
        row.is_default = True
        self.session.commit()
        self.session.refresh(row)
        return _address_to_domain(row)

    def remove(self, address_id: str) -> bool:
        row = self.session.get(m.CustomerAddress, address_id)
        if row is None:
            return False
        self.session.delete(row)
        self.session.commit()
        return True

    def _clear_default(self, customer_id: str, *, exclude: Optional[str] = None) -> None:
        rows = (
            self.session.query(m.CustomerAddress)
            .filter(m.CustomerAddress.customer_id == customer_id)
            .all()
        )
        for row in rows:
            if row.address_id != exclude:
                row.is_default = False


# ---------------------------------------------------------------------------
# M05 Catalog — Product
# ---------------------------------------------------------------------------
class ProductRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, product: Product) -> Product:
        self.session.add(
            m.Product(
                product_id=product.product_id,
                name=product.name,
                category_id=product.category_id,
                subcategory_id=product.subcategory_id,
                unit=product.unit,
                sku=product.sku,
                business_line=product.business_line,
                description=product.description,
                is_active=product.is_active,
                price=product.price,
                stock=product.stock,
            )
        )
        self.session.commit()
        return product

    def get(self, product_id: str) -> Optional[Product]:
        row = self.session.get(m.Product, product_id)
        return _product_to_domain(row) if row else None

    def remove(self, product_id: str) -> bool:
        row = self.session.get(m.Product, product_id)
        if row is None:
            return False
        self.session.delete(row)
        self.session.commit()
        return True

    def update(self, product_id: str, **changes: object) -> Optional[Product]:
        row = self.session.get(m.Product, product_id)
        if row is None:
            return None
        for field, value in changes.items():
            if hasattr(row, field):
                setattr(row, field, value)
        self.session.commit()
        self.session.refresh(row)
        return _product_to_domain(row)

    def all(self) -> List[Product]:
        return [_product_to_domain(r) for r in self.session.query(m.Product).all()]

    def find_by_sku(self, sku: str) -> Optional[Product]:
        row = self.session.query(m.Product).filter(m.Product.sku == sku).first()
        return _product_to_domain(row) if row else None

    def find_by_category(self, category_id: str) -> List[Product]:
        rows = self.session.query(m.Product).filter(m.Product.category_id == category_id).all()
        return [_product_to_domain(r) for r in rows]

    def find_by_business_line(self, business_line: str) -> List[Product]:
        rows = self.session.query(m.Product).filter(m.Product.business_line == business_line).all()
        return [_product_to_domain(r) for r in rows]

    def find_by_name(self, name_substring: str) -> List[Product]:
        needle = f"%{name_substring.strip().lower()}%"
        rows = self.session.query(m.Product).filter(m.Product.name.ilike(needle)).all()
        return [_product_to_domain(r) for r in rows]

    def __len__(self) -> int:
        return self.session.query(m.Product).count()


# ---------------------------------------------------------------------------
# M11 Cart
# ---------------------------------------------------------------------------
def _cart_item_to_orm(it: CartItem) -> m.CartItem:
    return m.CartItem(
        item_id=it.item_id,
        product_id=it.product_id,
        name=it.name,
        quantity=it.quantity,
        rate=it.rate,
        unit=it.unit,
        amount=it.amount,
    )


class CartRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, cart: Cart) -> Cart:
        row = m.Cart(cart_id=cart.cart_id, customer_id=cart.customer_id)
        row.items = [_cart_item_to_orm(it) for it in cart.items]
        self.session.add(row)
        self.session.commit()
        return cart

    def get(self, cart_id: str) -> Optional[Cart]:
        row = self.session.get(m.Cart, cart_id)
        return _cart_to_domain(row) if row else None

    def get_by_customer(self, customer_id: str) -> Optional[Cart]:
        row = (
            self.session.query(m.Cart)
            .filter(m.Cart.customer_id == customer_id)
            .order_by(m.Cart.cart_id)
            .first()
        )
        return _cart_to_domain(row) if row else None

    def get_or_create(self, customer_id: str) -> Cart:
        existing = self.get_by_customer(customer_id)
        if existing is not None:
            return existing
        return self.add(Cart(customer_id=customer_id))

    def add_item(
        self,
        cart_id: str,
        *,
        product_id: str,
        quantity: object,
        rate: object,
        unit: str = "piece",
        name: Optional[str] = None,
    ) -> Optional[Cart]:
        row = self.session.get(m.Cart, cart_id)
        if row is None:
            return None
        qty = Decimal(str(quantity))
        price = Decimal(str(rate))
        if qty <= 0 or price < 0:
            raise ValueError("CI-0002: quantity and rate must be >= 0")
        existing = next((it for it in row.items if it.product_id == product_id), None)
        if existing is not None:
            existing.quantity = existing.quantity + qty
            existing.amount = (existing.quantity * existing.rate).quantize(Decimal("0.01"))
        else:
            row.items.append(
                m.CartItem(
                    item_id=uuid.uuid4().hex,
                    product_id=product_id,
                    name=name,
                    quantity=qty,
                    rate=price,
                    unit=unit,
                    amount=(qty * price).quantize(Decimal("0.01")),
                )
            )
        self.session.commit()
        return self.get(cart_id)

    def set_item_quantity(self, cart_id: str, item_id: str, quantity: object) -> Optional[Cart]:
        qty = Decimal(str(quantity))
        if qty < 0:
            raise ValueError("CI-0002: quantity must be >= 0")
        item = self.session.get(m.CartItem, item_id)
        if item is None or item.cart_id != cart_id:
            return None
        if qty == 0:
            self.session.delete(item)
            self.session.commit()
            return self.get(cart_id)
        item.quantity = qty
        item.amount = (qty * item.rate).quantize(Decimal("0.01"))
        self.session.commit()
        return self.get(cart_id)

    def remove_item(self, cart_id: str, item_id: str) -> Optional[Cart]:
        item = self.session.get(m.CartItem, item_id)
        if item is None or item.cart_id != cart_id:
            return None
        self.session.delete(item)
        self.session.commit()
        return self.get(cart_id)

    def delete(self, cart_id: str) -> bool:
        row = self.session.get(m.Cart, cart_id)
        if row is None:
            return False
        self.session.delete(row)
        self.session.commit()
        return True

    def save(self, cart: Cart) -> Cart:
        row = self.session.get(m.Cart, cart.cart_id)
        if row is None:
            row = m.Cart(cart_id=cart.cart_id, customer_id=cart.customer_id)
            self.session.add(row)
        else:
            row.customer_id = cart.customer_id
        existing = {it.item_id: it for it in row.items}
        wanted = {it.item_id for it in cart.items}
        for item_id in list(existing):
            if item_id not in wanted:
                self.session.delete(existing[item_id])
        for it in cart.items:
            orm_item = existing.get(it.item_id)
            if orm_item is None:
                row.items.append(_cart_item_to_orm(it))
            else:
                orm_item.product_id = it.product_id
                orm_item.name = it.name
                orm_item.quantity = it.quantity
                orm_item.rate = it.rate
                orm_item.unit = it.unit
                orm_item.amount = it.amount
        self.session.commit()
        return cart


# ---------------------------------------------------------------------------
# M12 Order
# ---------------------------------------------------------------------------
class OrderRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, order: Order) -> Order:
        row = m.Order(
            order_id=order.order_id,
            customer_id=order.customer_id,
            status=order.status,
            business_line=order.business_line,
            payment_method=order.payment_method,
            payment_status=order.payment_status,
            payment_reference=order.payment_reference,
            restaurant_id=order.restaurant_id,
            delivery_address_id=order.delivery_address_id,
            delivery_address_text=order.delivery_address_text,
            created_at=order.created_at,
        )
        row.items = [
            m.OrderItem(
                item_id=it.item_id,
                product_id=it.product_id,
                quantity=it.quantity,
                rate=it.rate,
                unit=it.unit,
                amount=it.amount,
                name=it.name,
            )
            for it in order.items
        ]
        self.session.add(row)
        self.session.commit()
        return order

    def get(self, order_id: str) -> Optional[Order]:
        row = self.session.get(m.Order, order_id)
        return _order_to_domain(row) if row else None

    def list(self, customer_id: Optional[str] = None) -> List[Order]:
        query = self.session.query(m.Order)
        if customer_id is not None:
            query = query.filter(m.Order.customer_id == customer_id)
        return [_order_to_domain(r) for r in query.order_by(m.Order.created_at.desc()).all()]

    def count(self) -> int:
        return self.session.query(m.Order).count()

    def save(self, order: Order) -> Order:
        row = self.session.get(m.Order, order.order_id)
        if row is not None:
            row.status = order.status
            row.payment_method = order.payment_method
            row.payment_status = order.payment_status
            row.payment_reference = order.payment_reference
            self.session.commit()
        return order


# ---------------------------------------------------------------------------
# M10 Weighing
# ---------------------------------------------------------------------------
class WeighingRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add_weighing(self, weighing: Weighing) -> Weighing:
        self.session.add(
            m.Weighing(
                weighing_id=weighing.weighing_id,
                item_ref=weighing.item_ref,
                ordered_quantity=weighing.ordered_quantity,
                actual_weight=weighing.actual_weight,
                unit=weighing.unit,
                scale_id=weighing.scale_id,
                operator=weighing.operator,
                weighed_at=weighing.weighed_at,
            )
        )
        self.session.commit()
        return weighing

    def add_record(self, record: WeightRecord) -> WeightRecord:
        self.session.add(
            m.WeightRecord(
                record_id=record.record_id,
                item_ref=record.item_ref,
                weight=record.weight,
                unit=record.unit,
                scale_id=record.scale_id,
                recorded_at=record.recorded_at,
            )
        )
        self.session.commit()
        return record

    def records_for(self, item_ref: str) -> List[WeightRecord]:
        rows = (
            self.session.query(m.WeightRecord)
            .filter(m.WeightRecord.item_ref == item_ref)
            .order_by(m.WeightRecord.recorded_at)
            .all()
        )
        return [_weight_record_to_domain(r) for r in rows]


# ---------------------------------------------------------------------------
# M13 Billing
# ---------------------------------------------------------------------------
class BillRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, bill: Bill) -> Bill:
        row = m.Bill(
            bill_id=bill.bill_id,
            customer_id=bill.customer_id,
            discount=bill.discount,
            tax=bill.tax,
        )
        row.items = [
            m.InvoiceItem(
                product_id=it.product_id,
                description=it.description,
                quantity=it.quantity,
                rate=it.rate,
                tax_rate=it.tax_rate,
                amount=it.amount,
                tax_amount=it.tax_amount,
            )
            for it in bill.items
        ]
        self.session.add(row)
        self.session.commit()
        return bill

    def get(self, bill_id: str) -> Optional[Bill]:
        row = self.session.get(m.Bill, bill_id)
        return _bill_to_domain(row) if row else None

    def count(self) -> int:
        return self.session.query(m.Bill).count()


# ---------------------------------------------------------------------------
# M14 Payment
# ---------------------------------------------------------------------------
class PaymentRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, payment: m.Payment) -> m.Payment:
        self.session.add(payment)
        self.session.commit()
        return payment

    def get(self, payment_id: str) -> Optional[m.Payment]:
        return self.session.get(m.Payment, payment_id)

    def get_by_provider_order_id(self, provider_order_id: str) -> Optional[m.Payment]:
        return (
            self.session.query(m.Payment)
            .filter(m.Payment.provider_order_id == provider_order_id)
            .first()
        )

    def list_by_order(self, order_id: str) -> List[m.Payment]:
        return (
            self.session.query(m.Payment)
            .filter(m.Payment.order_id == order_id)
            .order_by(m.Payment.created_at)
            .all()
        )

    def mark_status(
        self,
        payment_id: str,
        status: str,
        *,
        provider_payment_id: Optional[str] = None,
    ) -> Optional[m.Payment]:
        row = self.session.get(m.Payment, payment_id)
        if row is None:
            return None
        row.status = status
        if provider_payment_id:
            row.provider_payment_id = provider_payment_id
        self.session.commit()
        return row


# ---------------------------------------------------------------------------
# B2B Enquiry (Corporate Trading)
# ---------------------------------------------------------------------------
class B2BEnquiryRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, enquiry: m.B2BEnquiry) -> m.B2BEnquiry:
        self.session.add(enquiry)
        self.session.commit()
        return enquiry

    def get(self, enquiry_id: str) -> Optional[m.B2BEnquiry]:
        return self.session.get(m.B2BEnquiry, enquiry_id)

    def list(self) -> List[m.B2BEnquiry]:
        return (
            self.session.query(m.B2BEnquiry)
            .order_by(m.B2BEnquiry.created_at.desc())
            .all()
        )

    def update_status(self, enquiry_id: str, status: str) -> Optional[m.B2BEnquiry]:
        row = self.session.get(m.B2BEnquiry, enquiry_id)
        if row is None:
            return None
        row.status = status
        self.session.commit()
        return row


# ---------------------------------------------------------------------------
# M65 Restaurant / Menu / Kitchen Order Queue (KOT)
# ---------------------------------------------------------------------------
class RestaurantRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    # -- restaurants ---------------------------------------------------------
    def add_restaurant(self, restaurant: Restaurant) -> Restaurant:
        self.session.add(
            m.Restaurant(
                restaurant_id=restaurant.restaurant_id,
                name=restaurant.name,
                area=restaurant.area,
                is_open=restaurant.is_open,
                prep_time_mins=restaurant.prep_time_mins,
            )
        )
        self.session.commit()
        return restaurant

    def get_restaurant(self, restaurant_id: str) -> Optional[Restaurant]:
        row = self.session.get(m.Restaurant, restaurant_id)
        return _restaurant_to_domain(row) if row else None

    def list_restaurants(self) -> List[Restaurant]:
        return [
            _restaurant_to_domain(r)
            for r in self.session.query(m.Restaurant).order_by(m.Restaurant.restaurant_id).all()
        ]

    def update_restaurant(self, restaurant_id: str, **changes: object) -> Optional[Restaurant]:
        row = self.session.get(m.Restaurant, restaurant_id)
        if row is None:
            return None
        for field, value in changes.items():
            if hasattr(row, field):
                setattr(row, field, value)
        self.session.commit()
        self.session.refresh(row)
        return _restaurant_to_domain(row)

    # -- menu items ----------------------------------------------------------
    def add_menu_item(self, item: MenuItem) -> MenuItem:
        self.session.add(
            m.MenuItem(
                item_id=item.item_id,
                restaurant_id=item.restaurant_id,
                name=item.name,
                price=item.price,
                category=item.category,
                is_veg=item.is_veg,
                is_available=item.is_available,
                position=item.position,
            )
        )
        self.session.commit()
        return item

    def get_menu_item(self, item_id: str) -> Optional[MenuItem]:
        row = self.session.get(m.MenuItem, item_id)
        return _menu_item_to_domain(row) if row else None

    def list_menu_items(self, restaurant_id: str) -> List[MenuItem]:
        rows = (
            self.session.query(m.MenuItem)
            .filter(m.MenuItem.restaurant_id == restaurant_id)
            .order_by(m.MenuItem.position, m.MenuItem.item_id)
            .all()
        )
        return [_menu_item_to_domain(r) for r in rows]

    def update_menu_item(self, item_id: str, **changes: object) -> Optional[MenuItem]:
        row = self.session.get(m.MenuItem, item_id)
        if row is None:
            return None
        for field, value in changes.items():
            if hasattr(row, field):
                setattr(row, field, value)
        self.session.commit()
        self.session.refresh(row)
        return _menu_item_to_domain(row)

    # -- kitchen orders (KOT) -------------------------------------------------
    def add_kot(self, kot: KitchenOrder) -> KitchenOrder:
        self.session.add(
            m.KitchenOrder(
                kot_id=kot.kot_id,
                restaurant_id=kot.restaurant_id,
                status=kot.status,
                items=[it.to_dict() for it in kot.items],
                created_at=kot.created_at,
            )
        )
        self.session.commit()
        return kot

    def get_kot(self, kot_id: str) -> Optional[KitchenOrder]:
        row = self.session.get(m.KitchenOrder, kot_id)
        return _kitchen_order_to_domain(row) if row else None

    def list_kots(self, restaurant_id: str) -> List[KitchenOrder]:
        rows = (
            self.session.query(m.KitchenOrder)
            .filter(m.KitchenOrder.restaurant_id == restaurant_id)
            .order_by(m.KitchenOrder.created_at)
            .all()
        )
        return [_kitchen_order_to_domain(r) for r in rows]

    def save_kot(self, kot: KitchenOrder) -> KitchenOrder:
        row = self.session.get(m.KitchenOrder, kot.kot_id)
        if row is not None:
            row.status = kot.status
            self.session.commit()
        return kot


# ---------------------------------------------------------------------------
# M61 Franchise Finance
# ---------------------------------------------------------------------------
class FranchiseFinanceRepository:
    """Persistence for franchise registrations, ledgers, and settlements."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def add_franchise(self, franchise_id: str, *, name: Optional[str] = None) -> m.Franchise:
        row = m.Franchise(
            franchise_id=franchise_id,
            name=name,
            status="active",
            created_at=time.time(),
        )
        self.session.add(row)
        self.session.commit()
        return row

    def get_franchise(self, franchise_id: str) -> Optional[m.Franchise]:
        return self.session.get(m.Franchise, franchise_id)

    def list_franchises(self) -> List[m.Franchise]:
        return self.session.query(m.Franchise).order_by(m.Franchise.franchise_id).all()

    def add_ledger_entry(
        self,
        franchise_id: str,
        entry_type: str,
        amount: object,
        *,
        business_line: str = "veg",
        category: Optional[str] = None,
        reference: str = "",
    ) -> m.FranchiseLedgerEntry:
        row = m.FranchiseLedgerEntry(
            franchise_id=franchise_id,
            entry_type=entry_type,
            amount=amount,
            business_line=business_line,
            category=category,
            reference=reference,
            created_at=time.time(),
        )
        self.session.add(row)
        self.session.commit()
        return row

    def ledger_entries(self, franchise_id: str) -> List[m.FranchiseLedgerEntry]:
        return (
            self.session.query(m.FranchiseLedgerEntry)
            .filter(m.FranchiseLedgerEntry.franchise_id == franchise_id)
            .order_by(m.FranchiseLedgerEntry.id)
            .all()
        )

    def income_total(self, franchise_id: str) -> Decimal:
        return self._total(franchise_id, "income")

    def expense_total(self, franchise_id: str) -> Decimal:
        return self._total(franchise_id, "expense")

    def _total(self, franchise_id: str, entry_type: str) -> Decimal:
        value = (
            self.session.query(m.FranchiseLedgerEntry.amount)
            .filter(
                m.FranchiseLedgerEntry.franchise_id == franchise_id,
                m.FranchiseLedgerEntry.entry_type == entry_type,
            )
            .all()
        )
        return sum((Decimal(str(row[0])) for row in value), Decimal("0"))

    def save_settlement(
        self,
        settlement_id: str,
        franchise_id: str,
        *,
        period: str = "",
        revenue: object = "0",
        expenses: object = "0",
        franchisee_advance: object = "0",
        franchisee_share: object = None,
        head_office_share: object = None,
        status: str = "draft",
    ) -> m.FranchiseSettlement:
        row = self.session.get(m.FranchiseSettlement, settlement_id)
        if row is None:
            row = m.FranchiseSettlement(
                settlement_id=settlement_id,
                franchise_id=franchise_id,
                period=period,
                revenue=revenue,
                expenses=expenses,
                franchisee_advance=franchisee_advance,
                franchisee_share=franchisee_share,
                head_office_share=head_office_share,
                status=status,
                created_at=time.time(),
            )
            self.session.add(row)
        else:
            row.period = period
            row.revenue = revenue
            row.expenses = expenses
            row.franchisee_advance = franchisee_advance
            row.franchisee_share = franchisee_share
            row.head_office_share = head_office_share
            row.status = status
        self.session.commit()
        return row

    def get_settlement(self, settlement_id: str) -> Optional[m.FranchiseSettlement]:
        return self.session.get(m.FranchiseSettlement, settlement_id)

    def list_settlements(self, franchise_id: Optional[str] = None) -> List[m.FranchiseSettlement]:
        query = self.session.query(m.FranchiseSettlement)
        if franchise_id is not None:
            query = query.filter(m.FranchiseSettlement.franchise_id == franchise_id)
        return query.order_by(m.FranchiseSettlement.created_at).all()

    def update_settlement(
        self,
        settlement_id: str,
        *,
        status: Optional[str] = None,
        franchisee_share: object = None,
        head_office_share: object = None,
    ) -> Optional[m.FranchiseSettlement]:
        row = self.session.get(m.FranchiseSettlement, settlement_id)
        if row is None:
            return None
        if status is not None:
            row.status = status
        if franchisee_share is not None:
            row.franchisee_share = franchisee_share
        if head_office_share is not None:
            row.head_office_share = head_office_share
        self.session.commit()
        return row


# ---------------------------------------------------------------------------
# M62 Territory & Geospatial
# ---------------------------------------------------------------------------
class TerritoryRepository:
    """Persistence for service areas and delivery zones."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def add_area(
        self,
        area_id: str,
        name: str,
        *,
        pincodes: Optional[List[str]] = None,
        cities: Optional[List[str]] = None,
    ) -> m.ServiceArea:
        row = m.ServiceArea(
            area_id=area_id,
            name=name,
            pincodes=list(pincodes or []),
            cities=list(cities or []),
        )
        self.session.add(row)
        self.session.commit()
        return row

    def get_area(self, area_id: str) -> Optional[m.ServiceArea]:
        return self.session.get(m.ServiceArea, area_id)

    def list_areas(self) -> List[m.ServiceArea]:
        return self.session.query(m.ServiceArea).order_by(m.ServiceArea.area_id).all()

    def add_zone(
        self,
        zone_id: str,
        branch_code: str,
        service_area_id: str,
        *,
        radius_km: object = "0",
        sla_days: int = 1,
        is_active: bool = True,
    ) -> m.DeliveryZone:
        row = m.DeliveryZone(
            zone_id=zone_id,
            branch_code=branch_code,
            service_area_id=service_area_id,
            radius_km=radius_km,
            sla_days=sla_days,
            is_active=is_active,
        )
        self.session.add(row)
        self.session.commit()
        return row

    def get_zone(self, zone_id: str) -> Optional[m.DeliveryZone]:
        return self.session.get(m.DeliveryZone, zone_id)

    def list_zones(self) -> List[m.DeliveryZone]:
        return self.session.query(m.DeliveryZone).order_by(m.DeliveryZone.zone_id).all()

    def zones_by_branch(self, branch_code: str) -> List[m.DeliveryZone]:
        return (
            self.session.query(m.DeliveryZone)
            .filter(m.DeliveryZone.branch_code == branch_code)
            .order_by(m.DeliveryZone.zone_id)
            .all()
        )


# ---------------------------------------------------------------------------
# M63 Consolidated Analytics
# ---------------------------------------------------------------------------
class AnalyticsRepository:
    """Persistence for branch metrics and consolidated income/expense entries."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def set_metric(self, branch_code: str, name: str, value: object) -> m.BranchMetric:
        row = (
            self.session.query(m.BranchMetric)
            .filter(
                m.BranchMetric.branch_code == branch_code,
                m.BranchMetric.name == name,
            )
            .first()
        )
        if row is None:
            row = m.BranchMetric(branch_code=branch_code, name=name, value=value)
            self.session.add(row)
        else:
            row.value = value
        self.session.commit()
        return row

    def metrics_for(self, branch_code: str) -> List[m.BranchMetric]:
        return (
            self.session.query(m.BranchMetric)
            .filter(m.BranchMetric.branch_code == branch_code)
            .order_by(m.BranchMetric.name)
            .all()
        )

    def branch_codes(self) -> List[str]:
        rows = self.session.query(m.BranchMetric.branch_code).distinct().all()
        return sorted(row[0] for row in rows)

    def metric_value(self, branch_code: str, name: str) -> Decimal:
        row = (
            self.session.query(m.BranchMetric)
            .filter(
                m.BranchMetric.branch_code == branch_code,
                m.BranchMetric.name == name,
            )
            .first()
        )
        return Decimal(str(row.value)) if row else Decimal("0")

    def add_entry(
        self,
        entry_type: str,
        amount: object,
        *,
        business_line: str = "veg",
        category: Optional[str] = None,
        reference: str = "",
    ) -> m.AnalyticsEntry:
        row = m.AnalyticsEntry(
            entry_type=entry_type,
            amount=amount,
            business_line=business_line,
            category=category,
            reference=reference,
            created_at=time.time(),
        )
        self.session.add(row)
        self.session.commit()
        return row

    def entries(self, entry_type: Optional[str] = None) -> List[m.AnalyticsEntry]:
        query = self.session.query(m.AnalyticsEntry)
        if entry_type is not None:
            query = query.filter(m.AnalyticsEntry.entry_type == entry_type)
        return query.order_by(m.AnalyticsEntry.id).all()

    def income_total(self) -> Decimal:
        return self._entry_total("income")

    def expense_total(self) -> Decimal:
        return self._entry_total("expense")

    def _entry_total(self, entry_type: str) -> Decimal:
        rows = (
            self.session.query(m.AnalyticsEntry.amount)
            .filter(m.AnalyticsEntry.entry_type == entry_type)
            .all()
        )
        return sum((Decimal(str(row[0])) for row in rows), Decimal("0"))

    def business_line_totals(self) -> Dict[str, Dict[str, Decimal]]:
        totals: Dict[str, Dict[str, Decimal]] = {}
        for row in self.entries():
            line = row.business_line or "other"
            bucket = totals.setdefault(line, {"income": Decimal("0"), "expense": Decimal("0")})
            bucket[row.entry_type] = bucket.get(row.entry_type, Decimal("0")) + Decimal(str(row.amount))
        for data in totals.values():
            data["profit"] = data["income"] - data["expense"]
        return totals


# ---------------------------------------------------------------------------
# M64 Governance & Compliance
# ---------------------------------------------------------------------------
class GovernanceRepository:
    """Persistence for policies, controls, compliance results, and audit logs."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def add_policy(
        self,
        policy_id: str,
        title: str,
        *,
        category: str = "operations",
        version: str = "1.0",
        content: str = "",
        status: str = "draft",
        mandatory: bool = False,
        owner: Optional[str] = None,
    ) -> m.Policy:
        row = m.Policy(
            policy_id=policy_id,
            title=title,
            category=category,
            version=version,
            content=content,
            status=status,
            mandatory=mandatory,
            owner=owner,
        )
        self.session.add(row)
        self.session.commit()
        return row

    def get_policy(self, policy_id: str) -> Optional[m.Policy]:
        return self.session.get(m.Policy, policy_id)

    def list_policies(
        self,
        *,
        category: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[m.Policy]:
        query = self.session.query(m.Policy)
        if category is not None:
            query = query.filter(m.Policy.category == category)
        if status is not None:
            query = query.filter(m.Policy.status == status)
        return query.order_by(m.Policy.policy_id).all()

    def update_policy(
        self,
        policy_id: str,
        *,
        status: Optional[str] = None,
        version: Optional[str] = None,
    ) -> Optional[m.Policy]:
        row = self.session.get(m.Policy, policy_id)
        if row is None:
            return None
        if status is not None:
            row.status = status
        if version is not None:
            row.version = version
        self.session.commit()
        return row

    def add_control(
        self,
        control_id: str,
        policy_id: str,
        description: str,
        *,
        severity: str = "medium",
        frequency: str = "monthly",
    ) -> m.ComplianceControl:
        row = m.ComplianceControl(
            control_id=control_id,
            policy_id=policy_id,
            description=description,
            severity=severity,
            frequency=frequency,
        )
        self.session.add(row)
        self.session.commit()
        return row

    def get_control(self, control_id: str) -> Optional[m.ComplianceControl]:
        return self.session.get(m.ComplianceControl, control_id)

    def list_controls(self) -> List[m.ComplianceControl]:
        return self.session.query(m.ComplianceControl).order_by(m.ComplianceControl.control_id).all()

    def add_result(
        self,
        franchise_id: str,
        control_id: str,
        passed: bool,
        *,
        notes: str = "",
        at: str = "",
    ) -> m.ComplianceResult:
        row = m.ComplianceResult(
            franchise_id=franchise_id,
            control_id=control_id,
            passed=passed,
            notes=notes,
            at=at,
        )
        self.session.add(row)
        self.session.commit()
        return row

    def results_for(self, franchise_id: str) -> List[m.ComplianceResult]:
        return (
            self.session.query(m.ComplianceResult)
            .filter(m.ComplianceResult.franchise_id == franchise_id)
            .order_by(m.ComplianceResult.id)
            .all()
        )

    def add_audit(
        self,
        actor: str,
        action: str,
        target: Optional[str] = None,
        details: Optional[dict] = None,
    ) -> m.GovernanceAuditLog:
        row = m.GovernanceAuditLog(
            actor=actor,
            action=action,
            target=target,
            details=details or {},
            created_at=time.time(),
        )
        self.session.add(row)
        self.session.commit()
        return row

    def audit_logs(self) -> List[m.GovernanceAuditLog]:
        return self.session.query(m.GovernanceAuditLog).order_by(m.GovernanceAuditLog.id).all()


