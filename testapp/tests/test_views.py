from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')
            
    def test_get_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)
            
    def test_post_endpoint_add_positive_floats(self):
        data = {'operation': 'add', 'num1': 12.34, 'num2': 56.78}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 69.12)

    def test_post_endpoint_add_negative_and_positive_floats(self):
        data = {'operation': 'add', 'num1': -10.5, 'num2': 25.2}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 14.7)

    def test_post_endpoint_add_invalid_input(self):
        data = {'operation': 'add', 'num1': 'abc', 'num2': 10.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])

    def test_post_endpoint_add_missing_input(self):
        data = {'operation': 'add', 'num1': 5.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Missing operation or numbers", response.data['error'])
        
    def test_post_endpoint_subtract_positive_floats(self):
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 5.2}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.3)

    def test_post_endpoint_subtract_negative_from_positive(self):
        data = {'operation': 'subtract', 'num1': 7.8, 'num2': -2.1}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 9.9)

    def test_post_endpoint_subtract_invalid_input(self):
        data = {'operation': 'subtract', 'num1': 'abc', 'num2': 5.2}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])

    def test_post_endpoint_subtract_missing_input(self):
        data = {'operation': 'subtract', 'num1': 10.5}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Missing operation or numbers", response.data['error'])

    def test_post_endpoint_multiply_positive_floats(self):
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 4.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

    def test_post_endpoint_multiply_positive_and_negative_float(self):
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': -4.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -10.0)

    def test_post_endpoint_multiply_reject_non_numeric_input(self):
        data = {'operation': 'multiply', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])

    def test_post_endpoint_divide_positive_floats(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

    def test_post_endpoint_divide_negative_by_positive(self):
        data = {'operation': 'divide', 'num1': -10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.0)

    def test_post_endpoint_divide_by_zero(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Division by zero is not allowed.", response.data['error'])

    def test_post_endpoint_divide_non_numeric_input(self):
        data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])

    def test_post_endpoint_persist_calculation_result(self):
        data = {'operation': 'add', 'num1': 5.0, 'num2': 3.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)
    
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)  # Verify the result is persisted

    def test_post_endpoint_update_calculation_result(self):
        data = {'operation': 'add', 'num1': 5.0, 'num2': 3.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)

        data = {'operation': 'subtract', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)

    def test_post_endpoint_clear_calculator(self):
        data = {'operation': 'add', 'num1': 5.0, 'num2': 3.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)

        data = {'operation': 'clear'}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)