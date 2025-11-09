from django.contrib import admin
from .models import Category,Book,BookCopy,StudentIssueRecord,ProfessorIssueRecord
# Register your models here.
admin.site.register(Category)
admin.site.register(Book)
admin.site.register(BookCopy)
admin.site.register(StudentIssueRecord)
admin.site.register(ProfessorIssueRecord)
