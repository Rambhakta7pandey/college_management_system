from rest_framework import serializers
from .models import Department, Faculty, Programme, Course,Classroom


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = "__all__"


class FacultySerializer(serializers.ModelSerializer):
    department = serializers.StringRelatedField()

    class Meta:
        model = Faculty
        fields = "__all__"


class ProgrammeSerializer(serializers.ModelSerializer):
    department = serializers.StringRelatedField()
    faculty = serializers.StringRelatedField()

    class Meta:
        model = Programme
        fields = "__all__"


class CourseSerializer(serializers.ModelSerializer):
    department = serializers.StringRelatedField()
    faculty = serializers.StringRelatedField()
    programme = serializers.StringRelatedField()

    class Meta:
        model = Course
        fields = "__all__"

class ClassroomSerializer(serializers.ModelSerializer):
    department = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Classroom
        fields = "__all__"