from rest_framework import generics, permissions
from .models import Discussion, Comment
from .serializers import DiscussionSerializer, CommentSerializer
from django.shortcuts import get_object_or_404

class DiscussionListCreateView(generics.ListCreateAPIView):
    serializer_class = DiscussionSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        course_id = self.kwargs.get("course_id")
        return Discussion.objects.filter(course_id=course_id).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, course_id=self.kwargs.get("course_id"))

class CommentCreateView(generics.CreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        discussion_id = self.kwargs.get("discussion_id")
        serializer.save(user=self.request.user, discussion_id=discussion_id)
