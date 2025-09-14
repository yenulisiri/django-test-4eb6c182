from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculator = Calculator.objects.create()
        self.assertIsInstance(calculator, Calculator)
        self.assertEqual(calculator.result, 0.0)
        
    def test_model_methods(self):
        calculator = Calculator.objects.create()
        self.assertEqual(calculator.add(2.5, 3.5), 6.0)
        self.assertEqual(calculator.subtract(5.0, 2.0), 3.0)
        self.assertEqual(calculator.multiply(2.0, 3.0), 6.0)
        self.assertEqual(calculator.divide(6.0, 2.0), 3.0)

        with self.assertRaises(ValueError) as context:
            calculator.divide(5.0, 0.0)
        self.assertTrue("Division by zero is not allowed." in str(context.exception))
        
        calculator.result = 10.0
        calculator.clear()
        self.assertEqual(calculator.getResult(), 0.0)