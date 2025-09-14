from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer

class CalculatorAPIView(APIView):
    def get(self, request):
        """
        Retrieves the current calculator state.
        """
        calculator, created = Calculator.objects.get_or_create(pk=1)  # Ensure only one calculator instance exists
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    def post(self, request):
        """
        Performs a calculation based on the provided operation and numbers.
        """
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({"error": "Missing operation or numbers"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format"}, status=status.HTTP_400_BAD_REQUEST)

        calculator, created = Calculator.objects.get_or_create(pk=1) # Ensure only one calculator instance exists

        try:
            if operation == 'add':
                result = calculator.add(num1, num2)
                operator = "+"
            elif operation == 'subtract':
                result = calculator.subtract(num1, num2)
                operator = "-"
            elif operation == 'multiply':
                result = calculator.multiply(num1, num2)
                operator = "*"
            elif operation == 'divide':
                result = calculator.divide(num1, num2)
                operator = "/"
            elif operation == 'clear':
                calculator.clear()
                calculator.save()
                result = calculator.getResult()
                operator = ""
            else:
                return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

            if operation != 'clear':
                calculator.result = result
                calculator.save()
            
            formatted_result = f"{num1} {operator} {num2} = {result}" if operation not in ["clear"] else "Calculator Cleared"
            serializer = CalculatorSerializer(calculator)
            response_data = {
                "result": serializer.data['result'],
                "message": formatted_result
            }
            return Response(response_data, status=status.HTTP_200_OK)

        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": "An unexpected error occurred"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)