# Create your models here.
from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.utils import timezone
ROLE_CHOICES = [
    ("admin", "Admin"),
    ("professor", "Professor"),
    ("student", "Student"),
]


class BaseUser(models.Model):
    """Common fields shared across all user types."""
    email = models.EmailField(unique=True)
    username=models.CharField(unique=True,max_length=50)
    password = models.CharField(max_length=255)
    full_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(default=timezone.now)

    class Meta:
        abstract = True

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.full_name


class AdminUser(BaseUser):
    role = models.CharField(max_length=20, default="admin", choices=ROLE_CHOICES)


class Professor(BaseUser):
    registration_no=models.CharField(max_length=30,unique=True)
    role = models.CharField(max_length=20, default="professor", choices=ROLE_CHOICES)
    department = models.ForeignKey("department_api.Department", on_delete=models.SET_NULL, null=True, blank=True)
    designation = models.CharField(max_length=50, blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    qualification=models.TextField()


class Student(BaseUser):
    role = models.CharField(max_length=20, default="student", choices=ROLE_CHOICES)
    registration=models.CharField(max_length=30,unique=True)
    roll_number = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey("department_api.Department", on_delete=models.SET_NULL, null=True, blank=True)
    programme = models.ForeignKey("department_api.Programme", on_delete=models.SET_NULL, null=True, blank=True)
    faculty=models.ForeignKey("department_api.Faculty",on_delete=models.SET_NULL,null=True,blank=True)
    year_of_study = models.PositiveSmallIntegerField(default=1)
    semester=models.PositiveSmallIntegerField(default=1)
    classroom=models.ForeignKey('department_api.Classroom',on_delete=models.CASCADE,default=1)
