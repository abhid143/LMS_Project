from rest_framework import viewsets, permissions, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Course, Section, Lesson, Video, Resource
from .serializers import CourseSerializer, LessonSerializer, VideoUploadSerializer, ResourceSerializer, SectionSerializer
from django.shortcuts import get_object_or_404

class IsInstructor(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_instructor)

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    def get_permissions(self):
        if self.action in ["create","update","partial_update","destroy","create_section","create_lesson","upload_video","add_resource"]:
            return [permissions.IsAuthenticated(), IsInstructor()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)

    @action(detail=True, methods=["post"], url_path="sections")
    def create_section(self, request, pk=None):
        course = self.get_object()
        serializer = SectionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        section = Section.objects.create(course=course, **serializer.validated_data)
        return Response(SectionSerializer(section).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"], url_path=r"sections/(?P<section_id>[^/.]+)/lessons")
    def create_lesson(self, request, pk=None, section_id=None):
        section = get_object_or_404(Section, pk=section_id, course_id=pk)
        serializer = LessonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        lesson = Lesson.objects.create(section=section, **serializer.validated_data)
        return Response(LessonSerializer(lesson).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"], url_path=r"lessons/(?P<lesson_id>[^/.]+)/upload-video")
    def upload_video(self, request, pk=None, lesson_id=None):
        lesson = get_object_or_404(Lesson, pk=lesson_id, section__course_id=pk)
        serializer = VideoUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(lesson=lesson)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"], url_path=r"lessons/(?P<lesson_id>[^/.]+)/add-resource")
    def add_resource(self, request, pk=None, lesson_id=None):
        lesson = get_object_or_404(Lesson, pk=lesson_id, section__course_id=pk)
        serializer = ResourceSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(lesson=lesson)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
