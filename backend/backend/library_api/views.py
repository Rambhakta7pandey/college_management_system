from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Category, Book, BookCopy, StudentIssueRecord,ProfessorIssueRecord
from .serializers import (
    CategorySerializer,
    BookSerializer,
    BookCopySerializer,
    ProfessorIssueRecordSerializer, StudentIssueRecordSerializer,
)


# -------------------------------------------------
# All ViewSets open for testing (no authentication)
# -------------------------------------------------

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by("name")
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by("title")
    serializer_class = BookSerializer
    permission_classes = [AllowAny]


class BookCopyViewSet(viewsets.ModelViewSet):
    queryset = BookCopy.objects.all()
    serializer_class = BookCopySerializer
    permission_classes = [AllowAny]


class StudentIssueRecordViewSet(viewsets.ModelViewSet):
    queryset = StudentIssueRecord.objects.all().order_by("-issue_date")
    serializer_class = StudentIssueRecordSerializer
    permission_classes = [AllowAny]

class ProfessorIssueRecordViewSet(viewsets.ModelViewSet):
    queryset = ProfessorIssueRecord.objects.all().order_by("-issue_date")
    serializer_class = ProfessorIssueRecordSerializer
    permission_classes = [AllowAny]
