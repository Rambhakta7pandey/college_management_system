from rest_framework import serializers
from .models import Staff, FeeStructure, Payment, Salary,ProfessorSalary
from django.contrib.auth.models import User

# Staff serializer
class StaffSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = '__all__'


# Fee Structure serializer
class FeeStructureSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeeStructure
        fields = '__all__'


# Payment serializer
class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'


# Salary serializer
class SalarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Salary
        fields = '__all__'

class ProfessorSalarySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfessorSalary
        fields = '__all__'
