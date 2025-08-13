from django.contrib import admin

# Register your models here.
from payments.models import *
admin.site.register(Payment)
