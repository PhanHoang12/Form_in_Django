from django.urls import path
from product import views

urlpatterns = [
    path("cart/", views.cart, name='cart'),
]