from decimal import Decimal

from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from catalog.models import Category, Product
from orders.models import Order

User = get_user_model()


class ForeignOrderCancelTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        category = Category.objects.create(name="Книги", slug="books")
        cls.book = Product.objects.create(
            category=category,
            name="Чистый код",
            slug="clean-code",
            sku="BK-1",
            price=Decimal("1000"),
            stock=5,
        )
        cls.owner = User.objects.create_user("owner", password="pass12345")
        cls.intruder = User.objects.create_user("intruder", password="pass12345")

    def place_order_as_owner(self):
        self.client.force_authenticate(self.owner)
        self.client.post("/api/cart/items/", {"product": self.book.pk, "quantity": 1})
        response = self.client.post(
            "/api/orders/",
            {
                "full_name": "Владелец",
                "phone": "8 (913) 000-00-00",
                "email": "owner@example.com",
                "delivery_method": "pickup",
            },
        )
        self.assertEqual(response.status_code, 201, response.data)
        return response.data["id"]

    def test_customer_cannot_cancel_foreign_order(self):
        order_id = self.place_order_as_owner()

        self.client.force_authenticate(self.intruder)
        response = self.client.post(f"/api/orders/{order_id}/cancel/")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(Order.objects.get(pk=order_id).status, Order.Status.NEW)

    def test_owner_can_cancel_own_order(self):
        order_id = self.place_order_as_owner()

        response = self.client.post(f"/api/orders/{order_id}/cancel/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["status"], "cancelled")
