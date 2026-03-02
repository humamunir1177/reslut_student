from rest_framework import serializers
from .models import *

from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = ['id', 'class_name']


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'


class ResultSerializer(serializers.ModelSerializer):
    grade = serializers.SerializerMethodField()
    class Meta:
        model = Result
        fields = '__all__'

    def get_grade(self, obj):
        if obj.marks >= 90:
            return "A+"
        elif obj.marks >= 80:
            return "A"
        elif obj.marks >= 70:
            return "B"
        elif obj.marks >= 50:
            return "C"
        else:
            return "F"