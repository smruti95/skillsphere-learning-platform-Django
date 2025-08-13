from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.shortcuts import get_object_or_404
from .models import ForumPost, ForumComment
from .serializers import ForumPostSerializer, ForumCommentSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


# ForumPost Views
class ForumPostListCreateAPIView(APIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    @swagger_auto_schema(
        operation_summary="List all forum posts",
        responses={200: ForumPostSerializer(many=True)}
    )
    def get(self, request):
        posts = ForumPost.objects.all()
        serializer = ForumPostSerializer(posts, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a forum post",
        request_body=ForumPostSerializer,
        responses={201: ForumPostSerializer, 400: 'Bad Request'}
    )
    def post(self, request):
        serializer = ForumPostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ForumPostDetailAPIView(APIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_object(self, pk):
        return get_object_or_404(ForumPost, pk=pk)

    @swagger_auto_schema(
        operation_summary="Retrieve a forum post",
        responses={200: ForumPostSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        post = self.get_object(pk)
        serializer = ForumPostSerializer(post)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a forum post",
        request_body=ForumPostSerializer,
        responses={200: ForumPostSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        post = self.get_object(pk)
        serializer = ForumPostSerializer(post, data=request.data, partial=False)
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_summary="Partially update a forum post",
        request_body=ForumPostSerializer,
        responses={200: ForumPostSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        post = self.get_object(pk)
        serializer = ForumPostSerializer(post, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_summary="Delete a forum post",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        post = self.get_object(pk)
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ForumCommentListCreateAPIView(APIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    @swagger_auto_schema(
        operation_summary="List comments for a post",
        responses={200: ForumCommentSerializer(many=True)}
    )
    def get(self, request, post_id):
        comments = ForumComment.objects.filter(post_id=post_id)
        serializer = ForumCommentSerializer(comments, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a comment for a post",
        request_body=ForumCommentSerializer,
        responses={201: ForumCommentSerializer, 400: 'Bad Request'}
    )
    def post(self, request, post_id):
        serializer = ForumCommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author=request.user, post_id=post_id)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ForumCommentDetailAPIView(APIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_object(self, pk):
        return get_object_or_404(ForumComment, pk=pk)

    @swagger_auto_schema(
        operation_summary="Retrieve a comment",
        responses={200: ForumCommentSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        comment = self.get_object(pk)
        serializer = ForumCommentSerializer(comment)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a comment",
        request_body=ForumCommentSerializer,
        responses={200: ForumCommentSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        comment = self.get_object(pk)
        serializer = ForumCommentSerializer(comment, data=request.data, partial=False)
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_summary="Partially update a comment",
        request_body=ForumCommentSerializer,
        responses={200: ForumCommentSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        comment = self.get_object(pk)
        serializer = ForumCommentSerializer(comment, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_summary="Delete a comment",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        comment = self.get_object(pk)
        comment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)