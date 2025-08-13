from django.contrib import admin

# Register your models here.
from mentorship.models import *
admin.site.register(MentorshipSession)
admin.site.register(Booking)
