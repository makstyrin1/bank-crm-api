from django.test import TestCase
from rest_framework.test import APITestCase
from .models import Customer
from django.urls import reverse


# Тестовый класс для проверки логики модели Customer (бизнес-правила)
class CustomerModelTest(TestCase):
    def setUp(self):
        # Создаём тестового клиента в базе данных через ORM
        self.customer = Customer.objects.create(
            inn="123456789012",
            full_name="ООО Тест",
            email="test@example.com",
            phone="+79500779944"
        )

    # корректное строковое представление объекта (__str__)
    def test_customer_str_representation(self):
        self.assertEqual(str(self.customer), "ООО Тест (123456789012)")

    # Тест: валидация уникальности email — попытка создать дубль должна вызвать ошибку
    def test_customer_email_unique(self):
        with self.assertRaises(Exception):
            Customer.objects.create(
                inn="111111111111",
                full_name="Дубль",
                email="test@example.com",
                phone="+79000000000"
            )

    # Тест: ИНН должен быть не короче 10 символов (валидация MinLengthValidator)
    def test_customer_inn_min_length(self):
        customer = Customer(
            inn="123456789",
            full_name="Короткий ИНН",
            email="short@example.com"
        )
        # Проверяем, что при попытке сохранения возникает ValidationError
        with self.assertRaises(Exception):
            customer.full_clean()
            customer.save()


# Тестовый класс для проверки работы REST API (HTTP-запросы)
class CustomerAPITest(APITestCase):
    def setUp(self):
        self.url = reverse('customer-list')

    def test_get_customers_empty(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, [])

    # Тест: успешное создание клиента через POST
    def test_create_customer_success(self):
        data = {
            "inn": "987654321098",
            "full_name": "ИП Сидоров",
            "email": "sidorov@example.com",
            "phone": "+79101234567"
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['email'], "sidorov@example.com")
        self.assertEqual(Customer.objects.count(), 1)

    # Тест: попытка создать клиента с некорректным ИНН (слишком короткий)
    def test_create_customer_invalid_inn(self):
        data = {
            "inn": "12345",
            "full_name": "Невалидный ИНН",
            "email": "invalid@example.com"
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('inn', response.data)
        self.assertEqual(Customer.objects.count(), 0)

    # Тест: попытка создать клиента с уже существующим email
    def test_create_customer_duplicate_email(self):
        Customer.objects.create(
            inn="111111111111",
            full_name="Первый клиент",
            email="duplicate@example.com"
        )
        data = {
            "inn": "222222222222",
            "full_name": "Второй клиент",
            "email": "duplicate@example.com"
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Customer.objects.count(), 1)
