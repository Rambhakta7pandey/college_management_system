from django.contrib import admin
from .models import Staff,Payment,Salary,ProfessorSalary,FeeStructure
# Register your models here.
admin.site.register(Staff)
admin.site.register(Payment)
admin.site.register(Salary)
admin.site.register(ProfessorSalary)
admin.site.register(FeeStructure)