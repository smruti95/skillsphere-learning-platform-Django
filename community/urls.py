from django.urls import path
from .views import *

urlpatterns = [
    path('forums/', ForumPostListCreateAPIView.as_view(), name='forum-list-create'),
    path('forums/<int:pk>/', ForumPostDetailAPIView.as_view(), name='forum-detail'),

    path('comment/', ForumCommentListCreateAPIView.as_view(), name='post-list-create'),
    path('comments/<int:pk>/', ForumCommentDetailAPIView.as_view(), name='post-detail'),

   
]
