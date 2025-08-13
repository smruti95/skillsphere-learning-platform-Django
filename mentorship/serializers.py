from rest_framework import serializers
from .models import *
class MentorshipSessionSerializer(serializers.ModelSerializer):
    mentor_name = serializers.CharField(source='mentor.username', read_only=True)

    class Meta:
        model = MentorshipSession
        fields = ['id', 'mentor', 'mentor_name', 'title', 'scheduled_at', 'meeting_link']
        read_only_fields = ['mentor', 'id']


class BookingSerializer(serializers.ModelSerializer):
    learner_name = serializers.CharField(source='learner.username', read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'session', 'learner', 'learner_name', 'booked_at']
        read_only_fields = ['learner', 'booked_at', 'id']

