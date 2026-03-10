from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine

# Импорт твоих классов админки
from .views import (
    UserAdmin,
    StoreAdmin,
    ProductAdmin,
    OrderAdmin,
    ReviewAdmin,
    CourierAdmin,
)

def setup_admin(app: FastAPI):
    admin = Admin(app, engine)

    # Подключаем твои классы
    admin.add_view(UserAdmin)
    admin.add_view(StoreAdmin)
    admin.add_view(ProductAdmin)
    admin.add_view(OrderAdmin)
    admin.add_view(ReviewAdmin)
    admin.add_view(CourierAdmin)