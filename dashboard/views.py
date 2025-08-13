from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from .models import SiteAnalytics
from .serializers import SiteAnalyticsSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class SiteAnalyticsListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_summary="List all site analytics records",
        responses={200: SiteAnalyticsSerializer(many=True)}
    )
    def get(self, request):
        analytics = SiteAnalytics.objects.all()
        serializer = SiteAnalyticsSerializer(analytics, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a new site analytics record",
        request_body=SiteAnalyticsSerializer,
        responses={201: SiteAnalyticsSerializer, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = SiteAnalyticsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SiteAnalyticsDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(SiteAnalytics, pk=pk)

    @swagger_auto_schema(
        operation_summary="Retrieve a site analytics record",
        responses={200: SiteAnalyticsSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        analytics = self.get_object(pk)
        serializer = SiteAnalyticsSerializer(analytics)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a site analytics record (partial allowed)",
        request_body=SiteAnalyticsSerializer,
        responses={200: SiteAnalyticsSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        analytics = self.get_object(pk)
        serializer = SiteAnalyticsSerializer(analytics, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_summary="Delete a site analytics record",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        analytics = self.get_object(pk)
        analytics.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)