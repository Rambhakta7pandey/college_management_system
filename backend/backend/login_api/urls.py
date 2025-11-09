from django.urls import path
from .views import (
    LoginView,RegisterAdminView,RegisterProfessorView,
    RegisterStudentView,AdminListView,AdminDetailView,ProfessorListView,
    ProfessorDetailView,StudentListView,StudentDetailView,
)

urlpatterns = [
    # Auth
    path("login/", LoginView.as_view(), name="login"),
    # Registrations (self-registration allowed)
    path("register/admin/", RegisterAdminView.as_view(), name="register_admin"),
    path("register/professor/", RegisterProfessorView.as_view(), name="register_professor"),
    path("register/student/", RegisterStudentView.as_view(), name="register_student"),

    # Admin CRUD
    path("admins/", AdminListView.as_view(), name="admin_list"),
    path("admins/<int:pk>/", AdminDetailView.as_view(), name="admin_detail"),

    # Professor CRUD
    path("professors/", ProfessorListView.as_view(), name="professor_list"),
    path("professors/<int:pk>/", ProfessorDetailView.as_view(), name="professor_detail"),

    # Student CRUD
    path("students/", StudentListView.as_view(), name="student_list"),
    path("students/<int:pk>/", StudentDetailView.as_view(), name="student_detail"),
]
