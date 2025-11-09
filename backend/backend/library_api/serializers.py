from rest_framework import serializers
from .models import Category, Book, BookCopy,StudentIssueRecord,ProfessorIssueRecord


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class BookSerializer(serializers.ModelSerializer):
    category = serializers.StringRelatedField()

    class Meta:
        model = Book
        fields = "__all__"


class BookCopySerializer(serializers.ModelSerializer):
    book = serializers.StringRelatedField()

    class Meta:
        model = BookCopy
        fields = "__all__"

class StudentIssueRecordSerializer(serializers.ModelSerializer):
    book_copy = serializers.StringRelatedField()
    student = serializers.StringRelatedField()

    class Meta:
        model = StudentIssueRecord
        fields = "__all__"

class ProfessorIssueRecordSerializer(serializers.ModelSerializer):
    book_copy = serializers.StringRelatedField()
    professor = serializers.StringRelatedField()

    class Meta:
        model = ProfessorIssueRecord
        fields = "__all__"
