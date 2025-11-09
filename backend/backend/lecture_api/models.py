from django.db import models
from django.utils import timezone


class Lecture(models.Model):
    professor = models.ForeignKey("login_api.Professor", on_delete=models.CASCADE, related_name="lectures")
    course = models.ForeignKey("department_api.Course", on_delete=models.CASCADE, related_name="lectures")
    classroom = models.ForeignKey("department_api.Classroom", on_delete=models.SET_NULL, null=True, blank=True)
    department=models.ForeignKey("department_api.Department",on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    start_time = models.TimeField()
    end_time = models.TimeField()
    topic = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "start_time"]

    def __str__(self):
        return f"{self.course.title} - {self.professor.full_name} ({self.date})"


class Attendance(models.Model):
    lecture = models.ForeignKey(Lecture, on_delete=models.CASCADE, related_name="attendances")
    student = models.ForeignKey("login_api.Student", on_delete=models.CASCADE, related_name="attendances")
    status = models.CharField(max_length=10, choices=[("present", "Present"), ("absent", "Absent")], default="present")
    marked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("lecture", "student")
        ordering = ["lecture", "student"]

    def __str__(self):
        return f"{self.student.full_name} - {self.status} ({self.lecture.date})"


class LeaveRequest(models.Model):
    applicant_type = models.CharField(max_length=20, choices=[("student", "Student"), ("professor", "Professor")])
    student = models.ForeignKey("login_api.Student", on_delete=models.SET_NULL, null=True, blank=True)
    reason = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=[("pending", "Pending"), ("approved", "Approved"), ("rejected", "Rejected")], default="pending")
    applied_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-applied_on"]

    def __str__(self):
        name = self.student.full_name if self.applicant_type == "student" else self.professor.full_name
        return f"Leave by {name} ({self.status})"


class Complaint(models.Model):
    filed_by_type = models.CharField(max_length=20, choices=[("student", "Student"), ("professor", "Professor")])
    student = models.ForeignKey("login_api.Student", on_delete=models.SET_NULL, null=True, blank=True)
    professor = models.ForeignKey("login_api.Professor", on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=[("open", "Open"), ("resolved", "Resolved")], default="open")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.status}"


class Exam(models.Model):
    course = models.ForeignKey("department_api.Course", on_delete=models.CASCADE, related_name="exams")
    exam_type = models.CharField(max_length=50, choices=[("midterm", "Midterm"), ("final", "Final"), ("quiz", "Quiz")])
    date = models.DateField(default=timezone.now)
    total_marks = models.PositiveIntegerField(default=100)
    classroom = models.ForeignKey("department_api.Classroom", on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return f"{self.course.title} - {self.exam_type}"


class Result(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name="results")
    student = models.ForeignKey("login_api.Student", on_delete=models.CASCADE, related_name="results")
    marks_obtained = models.FloatField(default=0)
    grade = models.CharField(max_length=5, blank=True, null=True)

    class Meta:
        unique_together = ("exam", "student")
        ordering = ["exam", "student"]

    def __str__(self):
        return f"{self.student.full_name} - {self.exam.course.title} ({self.exam.exam_type})"
