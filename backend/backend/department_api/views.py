from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Department, Faculty, Programme, Course,Classroom
from .serializers import (
    DepartmentSerializer,
    FacultySerializer,
    ProgrammeSerializer,
    CourseSerializer,
ClassroomSerializer)


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all().order_by("name")
    serializer_class = DepartmentSerializer


class FacultyViewSet(viewsets.ModelViewSet):
    queryset = Faculty.objects.all().order_by("name")
    serializer_class = FacultySerializer


class ProgrammeViewSet(viewsets.ModelViewSet):
    queryset = Programme.objects.all().order_by("name")
    serializer_class = ProgrammeSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().order_by("title")
    serializer_class = CourseSerializer

class ClassroomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.all().order_by("name")
    serializer_class = ClassroomSerializer