from django.contrib import admin
from .models import Lecture,LeaveRequest,Complaint,Exam,Result,Attendance
# Register your models here.
admin.site.register(Lecture)
admin.site.register(Attendance)
admin.site.register(Exam)
admin.site.register(Result)
admin.site.register(LeaveRequest)
admin.site.register(Complaint)
