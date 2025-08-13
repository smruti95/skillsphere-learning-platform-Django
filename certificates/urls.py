from django.urls import path
from .views import CertificateListCreateAPIView, CertificateDetailAPIView

urlpatterns = [
    path('certificates/', CertificateListCreateAPIView.as_view(), name='certificate-list-create'),
    path('certificates/<int:pk>/', CertificateDetailAPIView.as_view(), name='certificate-detail'),
]
