from django.shortcuts import render
from rest_framework import viewsets
from .models import Lecture, Attendance, LeaveRequest, Complaint, Exam, Result
from .serializers import (
    LectureSerializer,
    AttendanceSerializer,
    LeaveRequestSerializer,
    ComplaintSerializer,
    ExamSerializer,
    ResultSerializer,
)


class LectureViewSet(viewsets.ModelViewSet):
    queryset = Lecture.objects.all().order_by("-date")
    serializer_class = LectureSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer


class LeaveRequestViewSet(viewsets.ModelViewSet):
    queryset = LeaveRequest.objects.all().order_by("-applied_on")
    serializer_class = LeaveRequestSerializer


class ComplaintViewSet(viewsets.ModelViewSet):
    queryset = Complaint.objects.all().order_by("-created_at")
    serializer_class = ComplaintSerializer


class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.all().order_by("-date")
    serializer_class = ExamSerializer


class ResultViewSet(viewsets.ModelViewSet):
    queryset = Result.objects.all()
    serializer_class = ResultSerializer
