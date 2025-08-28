from django.core.cache import cache
from rest_framework.test import APITestCase
from django.contrib.auth.models import User, Group

class ProductCachingTestCase(APITestCase):
    def setUp(self):
        cache.clear()
        admin_group = Group.objects.create(name='Admin')
        self.admin = User.objects.create_user(username='admin', password='password123')
        self.admin.groups.add(admin_group)

    def test_product_list_is_cached(self):
        self.client.login(username='admin', password='password123')
        response1 = self.client.get('/api/v1/products/')
        self.assertEqual(response1.status_code, 200)
        cached_data = cache.get('product_list')
        self.assertIsNotNone(cached_data)
