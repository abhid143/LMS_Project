from rest_framework import serializers
from .models import Discussion, Comment

class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Comment
        fields = "__all__"
        read_only_fields = ("user","discussion","created_at")

class DiscussionSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    class Meta:
        model = Discussion
        fields = "__all__"
        read_only_fields = ("user","course","created_at")
