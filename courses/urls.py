from django.urls import path
from .views import (
    CourseListCreateAPIView, CourseRetrieveUpdateDeleteAPIView,
    LessonListCreateAPIView, LessonRetrieveUpdateDeleteAPIView,
    QuizListCreateAPIView, QuizRetrieveUpdateDeleteAPIView,
)

urlpatterns = [
    path('api/courses/', CourseListCreateAPIView.as_view(), name='course-list-create'),
    path('api/courses/<int:pk>/', CourseRetrieveUpdateDeleteAPIView.as_view(), name='course-detail'),
    
    path('api/lessons/', LessonListCreateAPIView.as_view(), name='lesson-list-create'),
    path('api/lessons/<int:pk>/', LessonRetrieveUpdateDeleteAPIView.as_view(), name='lesson-detail'),
    
    path('api/quizzes/', QuizListCreateAPIView.as_view(), name='quiz-list-create'),
    path('api/quizzes/<int:pk>/', QuizRetrieveUpdateDeleteAPIView.as_view(), name='quiz-detail'),
]
