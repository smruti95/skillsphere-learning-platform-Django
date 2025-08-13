from django.contrib import admin

# Register your models here.
from auditlog.models import *
admin.site.register(AuditLog)