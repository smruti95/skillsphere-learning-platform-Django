from django.db import models

# Create your models here.
from django.db import models
from accounts.models import User

class MentorshipSession(models.Model):
    mentor = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'mentor'})
    title = models.CharField(max_length=255)
    scheduled_at = models.DateTimeField()
    meeting_link = models.URLField()

class Booking(models.Model):
    session = models.ForeignKey(MentorshipSession, on_delete=models.CASCADE)
    learner = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'learner'})
    booked_at = models.DateTimeField(auto_now_add=True)
