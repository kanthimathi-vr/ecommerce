from django.urls import reverse
from rest_framework.test import APITestCase
from shop.models import Product, Category, User, Order, OrderItem


class ProductTests(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Test Category")
        Product.objects.create(
            name="Test Product",
            description="Test description",
            price=9.99,
            category=self.category
        )

    def test_product_list(self):
        url = reverse('v1:product-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data['results']), 1)  # because pagination is on


class OrderTests(APITestCase):
    def setUp(self):
        # Create category and product
        self.category = Category.objects.create(name="Electronics")
        self.product = Product.objects.create(
            name="Smartphone",
            description="A cool new phone",
            price=499.99,
            category=self.category
        )

        # Create user and log in
        self.user = User.objects.create_user(username="testuser", password="testpass")
        self.client.force_authenticate(user=self.user)

        # Create order
        self.order = Order.objects.create(user=self.user, status="pending")

        # Add product to order
        OrderItem.objects.create(order=self.order, product=self.product, quantity=2)

    def test_order_list(self):
        url = reverse('v1:order-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 1)
