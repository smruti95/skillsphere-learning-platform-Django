from rest_framework import serializers
from .models import *
class CertificateSerializer(serializers.ModelSerializer):
    certificate_file_url = serializers.SerializerMethodField()

    class Meta:
        model = Certificate
        fields = ['id', 'user', 'course', 'pdf_file', 'certificate_file_url', 'issued_at']
        read_only_fields = ['id', 'issued_at', 'certificate_file_url']

    def get_certificate_file_url(self, obj):
        request = self.context.get('request')
        if obj.pdf_file and request:
            return request.build_absolute_uri(obj.pdf_file.url)
        return None
