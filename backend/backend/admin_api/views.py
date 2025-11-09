from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Staff, FeeStructure, Payment, Salary,ProfessorSalary
from .serializers import StaffSerializer, FeeStructureSerializer, PaymentSerializer, SalarySerializer,ProfessorSalarySerializer
from rest_framework.permissions import IsAdminUser, AllowAny


# Staff viewset
class StaffViewSet(viewsets.ModelViewSet):
    queryset = Staff.objects.all()
    serializer_class = StaffSerializer
    permission_classes = [AllowAny]


# Fee Structure viewset
class FeeStructureViewSet(viewsets.ModelViewSet):
    queryset = FeeStructure.objects.all()
    serializer_class = FeeStructureSerializer
    permission_classes = [AllowAny]


# Payment viewset
class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [AllowAny]


# Salary viewset
class SalaryViewSet(viewsets.ModelViewSet):
    queryset = Salary.objects.all()
    serializer_class = SalarySerializer
    permission_classes = [AllowAny]

class ProfessorSalaryViewSet(viewsets.ModelViewSet):
    queryset = ProfessorSalary.objects.all()
    serializer_class = ProfessorSalarySerializer
    permission_classes = [AllowAny]