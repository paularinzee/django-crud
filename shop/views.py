from rest_framework import generics
from rest_framework.permissions import DjangoModelPermissionsOrAnonReadOnly
from rest_framework.throttling import ScopedRateThrottle
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.core.cache import cache

from .models import Product
from .serializers import ProductSerializer

CACHE_TIMEOUT = 60 * 15  # 15 minutes

# Helper to clear cached product list
def clear_product_cache():
    cache.delete('product_list')

@method_decorator(cache_page(CACHE_TIMEOUT), name='get')
class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [DjangoModelPermissionsOrAnonReadOnly]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'products'

    def perform_create(self, serializer):
        serializer.save()
        clear_product_cache()

@method_decorator(cache_page(CACHE_TIMEOUT), name='get')
class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [DjangoModelPermissionsOrAnonReadOnly]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'products'

    def perform_update(self, serializer):
        serializer.save()
        clear_product_cache()

    def perform_destroy(self, instance):
        instance.delete()
        clear_product_cache()
