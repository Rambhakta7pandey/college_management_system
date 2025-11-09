from rest_framework import generics, status, views
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .models import AdminUser, Professor, Student
from .serializers import (
    AdminSerializer,
    ProfessorSerializer,
    StudentSerializer,
    LoginSerializer,
)

# -----------------------------
# Helper: Generate JWT tokens
# -----------------------------
def get_tokens_for_user(user, role):
    """Generate JWT tokens and include role claim."""
    refresh = RefreshToken.for_user(user)
    refresh["role"] = role
    return {"refresh": str(refresh), "access": str(refresh.access_token)}


# -----------------------------
# Registration (Open Access)
# -----------------------------
class RegisterAdminView(generics.CreateAPIView):
    serializer_class = AdminSerializer
    queryset = AdminUser.objects.all()


class RegisterProfessorView(generics.CreateAPIView):
    serializer_class = ProfessorSerializer
    queryset = Professor.objects.all()


class RegisterStudentView(generics.CreateAPIView):
    serializer_class = StudentSerializer
    queryset = Student.objects.all()


# -----------------------------
# CRUD Views (Open Access)
# -----------------------------
class AdminListView(generics.ListCreateAPIView):
    queryset = AdminUser.objects.all()
    serializer_class = AdminSerializer


class AdminDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AdminUser.objects.all()
    serializer_class = AdminSerializer


class ProfessorListView(generics.ListCreateAPIView):
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializer


class ProfessorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializer


class StudentListView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


# -----------------------------
# Login (Open Access)
# -----------------------------
class LoginView(views.APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data["user"]
        role = serializer.validated_data["role"]
        tokens = get_tokens_for_user(user, role)

        response_data = {
            "refresh": tokens["refresh"],
            "access": tokens["access"],
            "role": role,
            "user_id": user.id,
            "email": user.email,
            "full_name": user.full_name,
        }

        return Response(response_data, status=status.HTTP_200_OK)
