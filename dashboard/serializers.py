from rest_framework import serializers
from .models import SiteAnalytics

class SiteAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteAnalytics
        fields = ['id', 'date', 'total_users', 'total_courses', 'total_revenue']
