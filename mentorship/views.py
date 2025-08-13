from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from .models import *
from .serializers import *
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

class MentorshipSessionListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_summary="List all mentorship sessions",
        responses={200: MentorshipSessionSerializer(many=True)}
    )
    def get(self, request):
        sessions = MentorshipSession.objects.all()
        serializer = MentorshipSessionSerializer(sessions, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a mentorship session",
        request_body=MentorshipSessionSerializer,
        responses={201: MentorshipSessionSerializer, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = MentorshipSessionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(mentor=request.user)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class MentorshipSessionDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(MentorshipSession, pk=pk)

    @swagger_auto_schema(
        operation_summary="Retrieve a mentorship session",
        responses={200: MentorshipSessionSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        session = self.get_object(pk)
        serializer = MentorshipSessionSerializer(session)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a mentorship session",
        request_body=MentorshipSessionSerializer,
        responses={200: MentorshipSessionSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        session = self.get_object(pk)
        serializer = MentorshipSessionSerializer(session, data=request.data)
        if serializer.is_valid():
            serializer.save(mentor=session.mentor)
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Delete a mentorship session",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        session = self.get_object(pk)
        session.delete()
        return Response(status=204)


class BookingListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_summary="List all bookings",
        responses={200: BookingSerializer(many=True)}
    )
    def get(self, request):
        bookings = Booking.objects.all()
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a booking",
        request_body=BookingSerializer,
        responses={201: BookingSerializer, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(learner=request.user)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class BookingDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(Booking, pk=pk)

    @swagger_auto_schema(
        operation_summary="Retrieve a booking",
        responses={200: BookingSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        booking = self.get_object(pk)
        serializer = BookingSerializer(booking)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a booking",
        request_body=BookingSerializer,
        responses={200: BookingSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        booking = self.get_object(pk)
        serializer = BookingSerializer(booking, data=request.data)
        if serializer.is_valid():
            serializer.save(learner=booking.learner)
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Delete a booking",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        booking = self.get_object(pk)
        booking.delete()
        return Response(status=204)
