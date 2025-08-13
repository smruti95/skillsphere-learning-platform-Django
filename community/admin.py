from django.contrib import admin

# Register your models here.
from community.models import *
admin.site.register(ForumPost)
admin.site.register(ForumComment)