from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Payment
from .serializers import PaymentSerializer
from drf_yasg.utils import swagger_auto_schema

class PaymentListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_summary="List all payments",
        responses={200: PaymentSerializer(many=True)}
    )
    def get(self, request):
        payments = Payment.objects.all()
        serializer = PaymentSerializer(payments, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a new payment",
        request_body=PaymentSerializer,
        responses={201: PaymentSerializer, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = PaymentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(learner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PaymentDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(Payment, pk=pk)

    @swagger_auto_schema(
        operation_summary="Retrieve a payment by ID",
        responses={200: PaymentSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        payment = self.get_object(pk)
        serializer = PaymentSerializer(payment)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a payment (partial allowed)",
        request_body=PaymentSerializer,
        responses={200: PaymentSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        payment = self.get_object(pk)
        serializer = PaymentSerializer(payment, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_summary="Delete a payment",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        payment = self.get_object(pk)
        payment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
