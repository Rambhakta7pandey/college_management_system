from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import AdminUser, Professor, Student


def email_exists_across_models(email):
    """Return True if email exists in any of the three user models."""
    return (
        AdminUser.objects.filter(email=email).exists()
        or Professor.objects.filter(email=email).exists()
        or Student.objects.filter(email=email).exists()
    )


def username_exists_across_models(username):
    return (
        AdminUser.objects.filter(username=username).exists()
        or Professor.objects.filter(username=username).exists()
        or Student.objects.filter(username=username).exists()
    )


class BaseUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, min_length=8)

    class Meta:
        model = None  # to be overridden
        fields = "__all__"

    def validate_email(self, value):
        instance = getattr(self, "instance", None)
        if instance and instance.email == value:
            return value
        if email_exists_across_models(value):
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def validate_username(self, value):
        instance = getattr(self, "instance", None)
        if instance and instance.username == value:
            return value
        if username_exists_across_models(value):
            raise serializers.ValidationError("A user with this username already exists.")
        return value

    def create(self, validated_data):
        raw_password = validated_data.pop("password")
        validated_data["password"] = make_password(raw_password)
        return super().create(validated_data)

    def update(self, instance, validated_data):
        raw_password = validated_data.get("password")
        if raw_password:
            validated_data["password"] = make_password(raw_password)
        return super().update(instance, validated_data)


class AdminSerializer(BaseUserSerializer):
    class Meta(BaseUserSerializer.Meta):
        model = AdminUser


class ProfessorSerializer(BaseUserSerializer):
    class Meta(BaseUserSerializer.Meta):
        model = Professor


class StudentSerializer(BaseUserSerializer):
    class Meta(BaseUserSerializer.Meta):
        model = Student


# -----------------------------
# Login Serializer (unchanged logic but returns user)
# -----------------------------
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        user = None
        role = None

        # Try admin
        try:
            user = AdminUser.objects.get(email=email)
            role = "admin"
        except AdminUser.DoesNotExist:
            pass

        # Try professor
        if not user:
            try:
                user = Professor.objects.get(email=email)
                role = "professor"
            except Professor.DoesNotExist:
                pass

        # Try student
        if not user:
            try:
                user = Student.objects.get(email=email)
                role = "student"
            except Student.DoesNotExist:
                pass

        if not user or not user.check_password(password):
            raise serializers.ValidationError("Invalid email or password")

        attrs["user"] = user
        attrs["role"] = role
        return attrs


# -----------------------------
# Token response serializer (for consistent output shape)
# -----------------------------
class TokenResponseSerializer(serializers.Serializer):
    refresh = serializers.CharField()
    access = serializers.CharField()
    role = serializers.CharField()
    user_id = serializers.IntegerField()
    full_name = serializers.CharField()
    email = serializers.EmailField()
