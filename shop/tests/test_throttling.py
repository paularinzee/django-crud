from rest_framework.test import APITestCase
from django.contrib.auth.models import User, Group
from rest_framework import status

class ProductThrottlingTestCase(APITestCase):
    def setUp(self):
        admin_group = Group.objects.create(name='Admin')
        self.admin = User.objects.create_user(username='admin', password='password123')
        self.admin.groups.add(admin_group)

    def test_anon_rate_limit(self):
        for _ in range(11):
            response = self.client.get('/api/v1/products/')
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)

    def test_user_rate_limit(self):
        self.client.login(username='admin', password='password123')
        for _ in range(61):
            response = self.client.get('/api/v1/products/')
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)
