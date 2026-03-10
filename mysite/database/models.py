from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, ForeignKey, Text, Table, DateTime, Column, Integer
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import datetime




order_products = Table(
    'order_products',
    Base.metadata,
    Column('order_id', Integer, ForeignKey('orders.id'), primary_key=True),
    Column('product_id', Integer, ForeignKey('products.id'), primary_key=True),
    Column('quantity', Integer, default=1)
)

class RoleChoices(str, PyEnum):
    client = "client"
    courier = "courier"
    store_owner = "store_owner"
    admin = "admin"

class OrderStatus(str, PyEnum):
    pending = "pending"
    accepted = "accepted"
    delivering = "delivering"
    delivered = "delivered"
    cancelled = "cancelled"

class CourierStatus(str, PyEnum):
    available = "available"
    busy = "busy"

class RefreshToken(Base):
    __tablename__ = "refresh_tokens"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    token: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    stores: Mapped[List["Store"]] = relationship("Store", back_populates="owner")
    client_orders: Mapped[List["Order"]] = relationship("Order", foreign_keys="Order.client_id", back_populates="client")
    courier_orders: Mapped[List["Order"]] = relationship("Order", foreign_keys="Order.courier_id", back_populates="courier")
    refresh_tokens: Mapped[List["RefreshToken"]] = relationship("RefreshToken", backref="user")


class Store(Base):
    __tablename__ = "stores"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    store_name: Mapped[str] = mapped_column(String(100))
    description: Mapped[Optional[str]] = mapped_column(Text)
    contact_info: Mapped[str] = mapped_column(String)
    address: Mapped[str] = mapped_column(String)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    owner: Mapped[User] = relationship("User", back_populates="stores")
    products: Mapped[List["Product"]] = relationship("Product", back_populates="store", cascade="all, delete-orphan")
    reviews: Mapped[List["Review"]] = relationship("Review", back_populates="store")


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)
    price: Mapped[int] = mapped_column(Integer)
    quantity: Mapped[int] = mapped_column(Integer)
    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"))

    store: Mapped[Store] = relationship(back_populates="products")


    orders: Mapped[List["Order"]] = relationship(
        "Order",
        secondary=order_products,
        back_populates="products"
    )



class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    courier_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id"))
    delivery_address: Mapped[str] = mapped_column(String)
    status: Mapped[OrderStatus] = mapped_column(Enum(OrderStatus), default=OrderStatus.pending)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    client: Mapped["User"] = relationship(foreign_keys=[client_id], back_populates="client_orders")
    courier: Mapped[Optional["User"]] = relationship(foreign_keys=[courier_id], back_populates="courier_orders")

    # Вот здесь добавляем many-to-many связь
    products: Mapped[List["Product"]] = relationship(
        "Product",
        secondary=order_products,
        back_populates="orders"
    )

class Courier(Base):
    __tablename__ = "couriers"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    status: Mapped[CourierStatus] = mapped_column(Enum(CourierStatus), default=CourierStatus.available)
    current_orders: Mapped[int] = mapped_column(Integer, default=0)


class Review(Base):
    __tablename__ = "reviews"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    store_id: Mapped[Optional[int]] = mapped_column(ForeignKey("stores.id"))
    courier_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id"))
    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    store: Mapped[Optional[Store]] = relationship("Store", back_populates="reviews")