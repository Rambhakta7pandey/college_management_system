from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CategoryViewSet,
    BookViewSet,
    BookCopyViewSet,
    StudentIssueRecordViewSet,
    ProfessorIssueRecordViewSet
)

router = DefaultRouter()
router.register(r"categories", CategoryViewSet)
router.register(r"books", BookViewSet)
router.register(r"book-copies", BookCopyViewSet)
router.register(r"stu-issues", StudentIssueRecordViewSet)
router.register(r"proff-issues", ProfessorIssueRecordViewSet)

urlpatterns = [
    path("api/library/", include(router.urls)),
]
