from rest_framework import serializers
from .models import ForumPost, ForumComment

class ForumCommentSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)  
    class Meta:
        model = ForumComment
        fields = ['id', 'post', 'author', 'content', 'created_at']
        read_only_fields = ['id', 'author', 'created_at']

class ForumPostSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    comments = ForumCommentSerializer(many=True, read_only=True)

    class Meta:
        model = ForumPost
        fields = ['id', 'course', 'author', 'title', 'content', 'created_at', 'comments']
        read_only_fields = ['id', 'author', 'created_at', 'comments']
