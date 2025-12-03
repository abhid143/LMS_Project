from django.contrib import admin
from .models import Course, Section, Lesson, Video, Resource

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id","title","instructor","price","is_published","created_at")
    search_fields = ("title","instructor__username")

@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ("id","course","title","order")

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("id","section","title","order","is_preview")

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("id","lesson","title","video_file","uploaded_at")

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("id","lesson","name","file")
