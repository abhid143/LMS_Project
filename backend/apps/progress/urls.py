from django.urls import path
from .views import EnrollCourseView, ReportProgressView

urlpatterns = [
    path("enroll/", EnrollCourseView.as_view(), name="enroll"),
    path("progress/report/", ReportProgressView.as_view(), name="report_progress"),
]
