from django.db import models

# Create your models here.
class SiteAnalytics(models.Model):
    date = models.DateField()
    total_users = models.PositiveIntegerField()
    total_courses = models.PositiveIntegerField()
    total_revenue = models.DecimalField(max_digits=10, decimal_places=2)
