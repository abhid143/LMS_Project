from rest_framework import generics, permissions
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Enrollment, LessonProgress
from .serializers import EnrollmentSerializer, LessonProgressSerializer
from apps.courses.models import Course, Lesson
from django.utils import timezone

class EnrollCourseView(generics.CreateAPIView):
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        course_id = request.data.get("course_id")
        course = get_object_or_404(Course, pk=course_id)
        enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
        return Response(EnrollmentSerializer(enrollment).data)

class ReportProgressView(generics.CreateAPIView):
    serializer_class = LessonProgressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        lesson_id = request.data.get("lesson_id")
        watched_seconds = int(request.data.get("watched_seconds", 0))
        completed = bool(request.data.get("completed", False))

        lesson = get_object_or_404(Lesson, pk=lesson_id)
        enrollment = get_object_or_404(Enrollment, user=request.user, course=lesson.section.course)
        progress, _ = LessonProgress.objects.get_or_create(enrollment=enrollment, lesson=lesson)
        progress.watched_seconds = max(progress.watched_seconds, watched_seconds)
        if completed and not progress.completed:
            progress.completed = True
            progress.completed_at = timezone.now()
        progress.save()
        return Response(LessonProgressSerializer(progress).data)
