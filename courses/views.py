from django.shortcuts import render
# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Course, Lesson, Quiz, Tag
from .serializers import CourseSerializer, LessonSerializer, QuizSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from  skillsphere.pagination import MyPagination
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
class CourseListCreateAPIView(APIView):
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'level']  
    search_fields = ['title', 'description']  
    ordering_fields = ['created_at', 'title']  
    ordering = ['-created_at']  
    pagination_class = MyPagination

    @swagger_auto_schema(
        operation_summary="List courses with filtering, search, ordering, and pagination",
        responses={200: CourseSerializer(many=True)}
    )
    def get(self, request):
        queryset = Course.objects.all()
        for backend in self.filter_backends:
            queryset = backend().filter_queryset(request, queryset, self)
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request)
        if page is not None:
            serializer = CourseSerializer(page, many=True)
            return paginator.get_paginated_response(serializer.data)
        serializer = CourseSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a new course",
        request_body=CourseSerializer,
        responses={201: CourseSerializer, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            course = serializer.save()
            return Response(CourseSerializer(course).data, status=201)
        return Response(serializer.errors, status=400)

class CourseRetrieveUpdateDeleteAPIView(APIView):
    def get_object(self, pk):
        try:
            return Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_summary="Retrieve a course by ID",
        responses={200: CourseSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        course = self.get_object(pk)
        if not course:
            return Response({"detail": "Not found."}, status=404)
        serializer = CourseSerializer(course)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a course (full update)",
        request_body=CourseSerializer,
        responses={200: CourseSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        course = self.get_object(pk)
        if not course:
            return Response({"detail": "Not found."}, status=404)
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            course = serializer.save()
            return Response(CourseSerializer(course).data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Partial update a course",
        request_body=CourseSerializer,
        responses={200: CourseSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        course = self.get_object(pk)
        if not course:
            return Response({"detail": "Not found."}, status=404)
        serializer = CourseSerializer(course, data=request.data, partial=True)
        if serializer.is_valid():
            course = serializer.save()
            return Response(CourseSerializer(course).data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Delete a course",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        course = self.get_object(pk)
        if not course:
            return Response({"detail": "Not found."}, status=404)
        course.delete()
        return Response(status=204)

# Similarly for Lesson APIs:

class LessonListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_summary="List all lessons",
        responses={200: LessonSerializer(many=True)}
    )
    def get(self, request):
        lessons = Lesson.objects.all()
        serializer = LessonSerializer(lessons, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a lesson",
        request_body=LessonSerializer,
        responses={201: LessonSerializer, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = LessonSerializer(data=request.data)
        if serializer.is_valid():
            lesson = serializer.save()
            return Response(LessonSerializer(lesson).data, status=201)
        return Response(serializer.errors, status=400)

class LessonRetrieveUpdateDeleteAPIView(APIView):
    def get_object(self, pk):
        try:
            return Lesson.objects.get(pk=pk)
        except Lesson.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_summary="Retrieve a lesson",
        responses={200: LessonSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        lesson = self.get_object(pk)
        if not lesson:
            return Response({"detail": "Not found."}, status=404)
        serializer = LessonSerializer(lesson)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a lesson",
        request_body=LessonSerializer,
        responses={200: LessonSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        lesson = self.get_object(pk)
        if not lesson:
            return Response({"detail": "Not found."}, status=404)
        serializer = LessonSerializer(lesson, data=request.data)
        if serializer.is_valid():
            lesson = serializer.save()
            return Response(LessonSerializer(lesson).data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Partial update a lesson",
        request_body=LessonSerializer,
        responses={200: LessonSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        lesson = self.get_object(pk)
        if not lesson:
            return Response({"detail": "Not found."}, status=404)
        serializer = LessonSerializer(lesson, data=request.data, partial=True)
        if serializer.is_valid():
            lesson = serializer.save()
            return Response(LessonSerializer(lesson).data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Delete a lesson",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        lesson = self.get_object(pk)
        if not lesson:
            return Response({"detail": "Not found."}, status=404)
        lesson.delete()
        return Response(status=204)

# And same for Quiz:

class QuizListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_summary="List all quizzes",
        responses={200: QuizSerializer(many=True)}
    )
    def get(self, request):
        quizzes = Quiz.objects.all()
        serializer = QuizSerializer(quizzes, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a quiz",
        request_body=QuizSerializer,
        responses={201: QuizSerializer, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = QuizSerializer(data=request.data)
        if serializer.is_valid():
            quiz = serializer.save()
            return Response(QuizSerializer(quiz).data, status=201)
        return Response(serializer.errors, status=400)

class QuizRetrieveUpdateDeleteAPIView(APIView):
    def get_object(self, pk):
        try:
            return Quiz.objects.get(pk=pk)
        except Quiz.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_summary="Retrieve a quiz",
        responses={200: QuizSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        quiz = self.get_object(pk)
        if not quiz:
            return Response({"detail": "Not found."}, status=404)
        serializer = QuizSerializer(quiz)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a quiz",
        request_body=QuizSerializer,
        responses={200: QuizSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        quiz = self.get_object(pk)
        if not quiz:
            return Response({"detail": "Not found."}, status=404)
        serializer = QuizSerializer(quiz, data=request.data)
        if serializer.is_valid():
            quiz = serializer.save()
            return Response(QuizSerializer(quiz).data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Partial update a quiz",
        request_body=QuizSerializer,
        responses={200: QuizSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        quiz = self.get_object(pk)
        if not quiz:
            return Response({"detail": "Not found."}, status=404)
        serializer = QuizSerializer(quiz, data=request.data, partial=True)
        if serializer.is_valid():
            quiz = serializer.save()
            return Response(QuizSerializer(quiz).data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Delete a quiz",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        quiz = self.get_object(pk)
        if not quiz:
            return Response({"detail": "Not found."}, status=404)
        quiz.delete()
        return Response(status=204)




