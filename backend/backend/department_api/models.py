from django.db import models
from django.utils import timezone


class Department(models.Model):
    """
    Represents an academic department within the college (e.g., Computer Science, Mechanical Engineering).
    """
    name = models.CharField(max_length=200, unique=True)
    code = models.CharField(max_length=20, unique=True)
    contact_number = models.CharField(max_length=14, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Department"
        verbose_name_plural = "Departments"

    def __str__(self):
        return f"{self.code} - {self.name}"


class Faculty(models.Model):
    """
    Represents a faculty or school within the college (e.g., Engineering, IT, Hotel Management).
    """
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="faculties"
    )
    qualifications = models.TextField(blank=True, null=True)
    credit_hours = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Faculty"
        verbose_name_plural = "Faculties"

    def __str__(self):
        return f"{self.code} - {self.name}"


class Programme(models.Model):
    """
    Represents an academic program (e.g., BE Computer, BIT, MIT, etc.)
    """
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="programmes"
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="programmes"
    )
    duration_years = models.PositiveSmallIntegerField(default=4)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    no_of_seats=models.PositiveIntegerField(default=48)
    price=models.FloatField(default=800000.00)
    no_of_semester=models.PositiveSmallIntegerField(default=8)

    class Meta:
        ordering = ["name"]
        verbose_name = "Programme"
        verbose_name_plural = "Programmes"

    def __str__(self):
        return f"{self.code} - {self.name}"


class Course(models.Model):
    """
    Represents a course offered by a department/programme (e.g., DSA, DBMS, etc.)
    """
    title = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    credit_hours = models.PositiveIntegerField(default=0)
    markings=models.TextField()
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="courses"
    )
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="courses"
    )
    programme = models.ForeignKey(
        Programme,
        on_delete=models.CASCADE,
        related_name="courses"
    )
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["title"]
        verbose_name = "Course"
        verbose_name_plural = "Courses"

    def __str__(self):
        return f"{self.code} - {self.title}"


class Classroom(models.Model):
    """
    Represents a physical or virtual classroom that can be assigned to lectures.
    """
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    capacity = models.PositiveIntegerField(default=50)
    location = models.CharField(max_length=100, blank=True, null=True)
    semester=models.PositiveSmallIntegerField(default=1)
    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="classrooms"
    )
    is_virtual = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Classroom"
        verbose_name_plural = "Classrooms"

    def __str__(self):
        return f"{self.code} - {self.name}"
