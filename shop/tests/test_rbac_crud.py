from django.contrib.auth.models import User, Group
from rest_framework.test import APITestCase
from rest_framework import status
from .test_helpers import create_initial_product  # optional helper
from shop.models import Product

class ProductRBACCRUDTestCase(APITestCase):
    def setUp(self):
        # Create groups
        admin_group = Group.objects.create(name='Admin')
        manager_group = Group.objects.create(name='Manager')
        customer_group = Group.objects.create(name='Customer')

        # Create users
        self.admin = User.objects.create_user(username='admin', password='password123')
        self.admin.groups.add(admin_group)

        self.manager = User.objects.create_user(username='manager', password='password123')
        self.manager.groups.add(manager_group)

        self.customer = User.objects.create_user(username='customer', password='password123')
        self.customer.groups.add(customer_group)

        # Create a product
        self.product = Product.objects.create(name='Laptop', price=1200)

    def test_admin_can_create_product(self):
        self.client.login(username='admin', password='password123')
        response = self.client.post('/api/v1/products/', {'name': 'Phone', 'price': 800})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
