from django.contrib import admin
from .models import Department,Faculty,Programme,Course,Classroom
# Register your models here.
admin.site.register(Department)
admin.site.register(Faculty)
admin.site.register(Programme)
admin.site.register(Course)
admin.site.register(Classroom)
