from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    publisher = models.CharField(max_length=150, blank=True, null=True)
    isbn = models.CharField(max_length=20, unique=True)
    edition = models.CharField(max_length=50, blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="books")
    total_copies = models.PositiveIntegerField(default=1)
    available_copies = models.PositiveIntegerField(default=1)
    added_on = models.DateTimeField(default=timezone.now)
    no_of_pages=models.PositiveIntegerField()
    price=models.FloatField()

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return f"{self.title} ({self.isbn})"


class BookCopy(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="copies")
    copy_number = models.PositiveIntegerField()
    status = models.CharField(
        max_length=20,
        choices=[("available", "Available"), ("issued", "Issued"), ("lost", "Lost")],
        default="available"
    )

    class Meta:
        unique_together = ("book", "copy_number")

    def __str__(self):
        return f"{self.book.title} - Copy {self.copy_number}"


class StudentIssueRecord(models.Model):
    book_copy = models.ForeignKey(BookCopy, on_delete=models.CASCADE, related_name="student_issues")
    student = models.ForeignKey('login_api.Student', on_delete=models.CASCADE, related_name="borrowed_books")
    issue_date = models.DateField(default=timezone.now)
    due_date = models.DateField()
    return_date = models.DateField(blank=True, null=True)
    fine_amount = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)

    class Meta:
        ordering = ["-issue_date"]

    def __str__(self):
        return f"Issue: {self.book_copy} → {self.student.member_id}"

class ProfessorIssueRecord(models.Model):
    book_copy = models.ForeignKey(BookCopy, on_delete=models.CASCADE, related_name="professor_issues")
    professor = models.ForeignKey('login_api.Professor', on_delete=models.CASCADE, related_name="borrowed_books")
    issue_date = models.DateField(default=timezone.now)
    due_date = models.DateField()
    return_date = models.DateField(blank=True, null=True)
    fine_amount = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)

    class Meta:
        ordering = ["-issue_date"]

    def __str__(self):
        return f"Issue: {self.book_copy} → {self.professor.professor_id}"

