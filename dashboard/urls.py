from django.urls import path
from .views import SiteAnalyticsListCreateAPIView, SiteAnalyticsDetailAPIView

urlpatterns = [
    path('analytics/', SiteAnalyticsListCreateAPIView.as_view(), name='analytics-list-create'),
    path('analytics/<int:pk>/', SiteAnalyticsDetailAPIView.as_view(), name='analytics-detail'),
]
