from django.contrib import admin
from .models import AdminUser,Professor,Student
# Register your models here.
admin.site.register(AdminUser)
admin.site.register(Professor)
admin.site.register(Student)