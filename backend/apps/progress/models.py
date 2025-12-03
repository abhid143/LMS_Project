from django.db import models
from django.conf import settings
from apps.courses.models import Course, Lesson

User = settings.AUTH_USER_MODEL

class Enrollment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="enrollments")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    enrolled_at = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    class Meta:
        unique_together = ("user","course")

    def __str__(self):
        return f"{self.user} -> {self.course}"

class LessonProgress(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name="progress")
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    watched_seconds = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ("enrollment","lesson")

    def __str__(self):
        return f"{self.enrollment.user} - {self.lesson} - {self.completed}"
