from django.db import models

# Create your models here.
from django.db import models
from accounts.models import User
from courses.models import Course

class Payment(models.Model):
    learner = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'learner'})
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    payment_method = models.CharField(max_length=50)  
    paid_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='completed')
