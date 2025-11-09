# Create your models here.
from django.db import models
from django.contrib.auth.models import User


# Staff model
class Staff(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.ForeignKey("department_api.Department", on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username


# Fee Structure
class FeeStructure(models.Model):
    course = models.CharField(max_length=100)
    fee_type = models.CharField(max_length=50)  # tuition, hostel, lab, etc.
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.course} - {self.fee_type}"


# Payment / Invoice
class Payment(models.Model):
    STATUS_CHOICES = [
        ('PAID', 'Paid'),
        ('UNPAID', 'Unpaid'),
    ]

    student = models.ForeignKey("login_api.Student", on_delete=models.SET_NULL, null=True, blank=True)
    fee_structure = models.ForeignKey(FeeStructure, on_delete=models.CASCADE)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField(auto_now_add=True)
    payment_method = models.CharField(max_length=50, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='UNPAID')

    def __str__(self):
        return f"{self.student.username} - {self.fee_structure}"


# Salary
class Salary(models.Model):
    PAYMENT_STATUS = [
        ('PAID', 'Paid'),
        ('PENDING', 'Pending'),
    ]

    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    month = models.DateField()  # usually use first day of the month
    basic_pay = models.DecimalField(max_digits=10, decimal_places=2)
    allowances = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=10, decimal_places=2)
    payment_status = models.CharField(max_length=10, choices=PAYMENT_STATUS, default='PENDING')

    def __str__(self):
        return f"{self.staff} - {self.month.strftime('%B %Y')}"

class ProfessorSalary(models.Model):
    PAYMENT_STATUS = [
        ('PAID', 'Paid'),
        ('PENDING', 'Pending'),
    ]

    professor = models.ForeignKey("login_api.Professor", on_delete=models.SET_NULL, null=True, blank=True)
    month = models.DateField()  # usually use first day of the month
    basic_pay = models.DecimalField(max_digits=10, decimal_places=2)
    allowances = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=10, decimal_places=2)
    payment_status = models.CharField(max_length=10, choices=PAYMENT_STATUS, default='PENDING')

    def __str__(self):
        return f"{self.professor} - {self.month.strftime('%B %Y')}"
