from django.urls import path
from .views import DiscussionListCreateView, CommentCreateView

urlpatterns = [
    path("course/<int:course_id>/", DiscussionListCreateView.as_view(), name="discussion_list_create"),
    path("<int:discussion_id>/comment/", CommentCreateView.as_view(), name="comment_create"),
]
