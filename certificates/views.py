from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from drf_yasg.utils import swagger_auto_schema
from .models import Certificate
from .serializers import CertificateSerializer
from drf_yasg import openapi
class CertificateListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_summary="List all certificates",
        responses={200: CertificateSerializer(many=True)}
    )
    def get(self, request):
        certificates = Certificate.objects.all()
        serializer = CertificateSerializer(certificates, many=True, context={'request': request})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a new certificate",
        request_body=CertificateSerializer,
        responses={201: CertificateSerializer, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = CertificateSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CertificateDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(Certificate, pk=pk)

    @swagger_auto_schema(
        operation_summary="Retrieve certificate details",
        responses={200: CertificateSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        certificate = self.get_object(pk)
        serializer = CertificateSerializer(certificate, context={'request': request})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a certificate",
        request_body=CertificateSerializer,
        responses={200: CertificateSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        certificate = self.get_object(pk)
        serializer = CertificateSerializer(certificate, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
