from rest_framework import serializers
from .models import Course, Section, Lesson, Video, Resource
from django.shortcuts import get_object_or_404
from apps.accounts.serializers import UserSerializer

class VideoUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Video
        fields = ["id","title","video_file","duration_seconds","uploaded_at"]

class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = ["id","name","file"]

class LessonSerializer(serializers.ModelSerializer):
    videos = VideoUploadSerializer(many=True, read_only=True)
    resources = ResourceSerializer(many=True, read_only=True)
    class Meta:
        model = Lesson
        fields = ["id","title","description","order","is_preview","videos","resources"]

class SectionSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)
    class Meta:
        model = Section
        fields = ["id","title","order","lessons"]

class CourseSerializer(serializers.ModelSerializer):
    instructor = UserSerializer(read_only=True)
    sections = SectionSerializer(many=True, read_only=True)
    class Meta:
        model = Course
        fields = ["id","title","slug","description","price","is_published","thumbnail","instructor","sections"]
