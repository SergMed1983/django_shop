from django.urls import path

from . import views

app_name = "shop"

urlpatterns = [
    path("", views.index, name="index"),
    # Новый маршрут: /products/1/ (где 1 - это pk товара)
    path("products/<int:pk>/", views.product_detail, name="product_detail"),
]
