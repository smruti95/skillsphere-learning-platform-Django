
from django.urls import path

from accounts.views import *
urlpatterns = [
    path('register/',RegisterView.as_view(),name='reg'),
    path('login/',LoginView.as_view(),name='log'),


]
