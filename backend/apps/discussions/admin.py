from django.contrib import admin
from .models import Discussion, Comment

@admin.register(Discussion)
class DiscussionAdmin(admin.ModelAdmin):
    list_display = ("id","course","user","title","created_at")
    search_fields = ("title","user__username")

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id","discussion","user","text","created_at")
