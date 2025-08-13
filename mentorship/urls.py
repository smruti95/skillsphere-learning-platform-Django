from django.urls import path
from .views import (
    MentorshipSessionListCreateAPIView, MentorshipSessionDetailAPIView,
    BookingListCreateAPIView, BookingDetailAPIView,
)

urlpatterns = [
    path('sessions/', MentorshipSessionListCreateAPIView.as_view(), name='session-list-create'),
    path('sessions/<int:pk>/', MentorshipSessionDetailAPIView.as_view(), name='session-detail'),

    path('bookings/', BookingListCreateAPIView.as_view(), name='booking-list-create'),
    path('bookings/<int:pk>/', BookingDetailAPIView.as_view(), name='booking-detail'),
]
