from rest_framework import serializers
from .models import Enrollment, LessonProgress

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = ["id","course","enrolled_at","active"]

class LessonProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = LessonProgress
        fields = ["id","enrollment","lesson","completed","completed_at","watched_seconds"]
