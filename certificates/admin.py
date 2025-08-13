from django.contrib import admin

# Register your models here.
from certificates.models import *
admin.site.register(Certificate)