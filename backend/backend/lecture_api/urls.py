from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    LectureViewSet,
    AttendanceViewSet,
    LeaveRequestViewSet,
    ComplaintViewSet,
    ExamViewSet,
    ResultViewSet,
)

router = DefaultRouter()
router.register(r"lectures", LectureViewSet)
router.register(r"attendance", AttendanceViewSet)
router.register(r"leaves", LeaveRequestViewSet)
router.register(r"complaints", ComplaintViewSet)
router.register(r"exams", ExamViewSet)
router.register(r"results", ResultViewSet)

urlpatterns = [
    path("api/lecture/", include(router.urls)),
]
