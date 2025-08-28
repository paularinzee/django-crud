from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from .views import ProductListCreateView, ProductDetailView

urlpatterns = [
    path("v1/products/", ProductListCreateView.as_view(), name="product-list"),
    path("v1/products/<int:pk>/", ProductDetailView.as_view(), name="product-detail"),

     # Token authentication endpoint for external apps
    #path("v1/token-auth/", obtain_auth_token, name="api_token_auth"),
]
