from django.test import TestCase
from rest_framework.test import APIClient

from .models import Inventory, Product


class InventoryApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.product = Product.objects.create(
            sku='INV-001',
            name='Inventory Test Product',
            description='',
            price='99.99',
        )

    def test_inventory_can_be_created_via_api(self):
        response = self.client.post(
            '/api/inventory/',
            {
                'product': self.product.id,
                'quantity': 15,
                'updated_by': 'test-user',
            },
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Inventory.objects.count(), 1)
        inventory = Inventory.objects.get(product=self.product)
        self.assertEqual(inventory.quantity, 15)
        self.assertEqual(inventory.updated_by, 'test-user')
