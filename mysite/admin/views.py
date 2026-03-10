# mysite/admin/views.py
from sqladmin import ModelView
from mysite.database.models import User, Store, Product, Order, Review, Courier


class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.username, User.email, User.role, User.created_at]


class StoreAdmin(ModelView, model=Store):
    column_list = [Store.id, Store.store_name, Store.owner_id, Store.contact_info, Store.address]


class ProductAdmin(ModelView, model=Product):
    column_list = [Product.id, Product.product_name, Product.store_id, Product.price, Product.quantity]


class OrderAdmin(ModelView, model=Order):
    column_list = [
        Order.id,
        Order.client_id,
        Order.courier_id,
        Order.delivery_address,
        Order.status,
        Order.created_at,
    ]


class ReviewAdmin(ModelView, model=Review):
    column_list = [
        Review.id,
        Review.client_id,
        Review.store_id,
        Review.courier_id,
        Review.rating,
        Review.comment,
        Review.created_at,
    ]


class CourierAdmin(ModelView, model=Courier):
    column_list = [Courier.id, Courier.user_id, Courier.status, Courier.current_orders]