from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, EmailStr
from typing import Optional


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int] = None
    avatar: Optional[str] = None
    phone_number: Optional[str] = None

    class Config:
        orm_mode = True


class UserLoginSchema(BaseModel):
    username: str
    password: str

    class Config:
        orm_mode = True
class CourierStatus(str, Enum):
    available = "available"
    busy = "busy"


# ---------------- PRODUCT ----------------

class ProductInputSchema(BaseModel):
    product_name: str
    description: str
    price: int
    quantity: int
    store_id: int


class ProductOutSchema(ProductInputSchema):
    id: int

    class Config:
        from_attributes = True


# ---------------- COURIER ----------------

class CourierInputSchema(BaseModel):
    user_id: int
    status: CourierStatus
    current_orders: int


class CourierOutSchema(CourierInputSchema):
    id: int

    class Config:
        from_attributes = True


# ---------------- REVIEW ----------------

class ReviewInputSchema(BaseModel):
    client_id: int
    store_id: Optional[int] = None
    courier_id: Optional[int] = None
    rating: int
    comment: str


class ReviewOutSchema(ReviewInputSchema):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True




class RoleChoices(str, Enum):
    client = "client"
    courier = "courier"
    store_owner = "store_owner"
    admin = "admin"


class OrderStatus(str, Enum):
    pending = "pending"
    accepted = "accepted"
    delivering = "delivering"
    delivered = "delivered"
    cancelled = "cancelled"


# ---------------- USERS ----------------

class UserInputSchema(BaseModel):
    username: str
    email: EmailStr
    password: str
    phone_number: Optional[str] = None
    role: RoleChoices


class UserOutSchema(UserInputSchema):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# ---------------- STORES ----------------

class StoreInputSchema(BaseModel):
    store_name: str
    description: Optional[str]
    contact_info: str
    address: str
    owner_id: int


class StoreOutSchema(StoreInputSchema):
    id: int

    class Config:
        from_attributes = True


# ---------------- ORDERS ----------------

class OrderInputSchema(BaseModel):
    client_id: int
    courier_id: Optional[int] = None
    delivery_address: str
    status: OrderStatus


class OrderOutSchema(OrderInputSchema):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True