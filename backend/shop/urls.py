from django.urls import path
from .views import (
    ContactMessageCreateView,
    LoginView,
    NewsletterSubscribeView,
    OrderListCreateView,
    ProductDetailView,
    ProductListView,
    SignupView,
)

urlpatterns = [
    path("products/", ProductListView.as_view(), name="product-list"),
    path("products/<int:pk>/", ProductDetailView.as_view(), name="product-detail"),
    path("auth/signup/", SignupView.as_view(), name="auth-signup"),
    path("auth/login/", LoginView.as_view(), name="auth-login"),
    path("orders/", OrderListCreateView.as_view(), name="order-list-create"),
    path("contact/", ContactMessageCreateView.as_view(), name="contact-create"),
    path("newsletter/", NewsletterSubscribeView.as_view(), name="newsletter-subscribe"),
]
