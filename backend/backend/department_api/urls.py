from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DepartmentViewSet, FacultyViewSet, ProgrammeViewSet, CourseViewSet, ClassroomViewSet

router = DefaultRouter()
router.register(r"departments", DepartmentViewSet)
router.register(r"faculties", FacultyViewSet)
router.register(r"programmes", ProgrammeViewSet)
router.register(r"courses", CourseViewSet)
router.register(r'classroom',ClassroomViewSet)

urlpatterns = [
    path("api/department/", include(router.urls)),
]
