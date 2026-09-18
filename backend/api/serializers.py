from datetime import date
from rest_framework import serializers
from .models import *

class ClassRoomSerializer(serializers.ModelSerializer):
    student_count = serializers.IntegerField(read_only=True)
    assignment_count = serializers.IntegerField(read_only=True)
    class Meta: model = ClassRoom; fields = "__all__"; read_only_fields = ["id","created_at"]
    def validate_year(self, v):
        if v not in (1,2,3,4): raise serializers.ValidationError("Year must be between 1 and 4.")
        return v

class StudentSerializer(serializers.ModelSerializer):
    class_name = serializers.CharField(source="class_room.name", read_only=True)
    class Meta: model = Student; fields = "__all__"; read_only_fields = ["id","created_at","class_name"]
    def validate_name(self,v):
        v=v.strip()
        if not v: raise serializers.ValidationError("Name cannot be empty.")
        return v
    def validate_roll_number(self,v): return v.strip().upper()
    def validate_year(self,v):
        if v not in (1,2,3,4): raise serializers.ValidationError("Year must be between 1 and 4.")
        return v

class AssignmentSerializer(serializers.ModelSerializer):
    class_name = serializers.CharField(source="class_room.name", read_only=True)
    submission_count = serializers.IntegerField(read_only=True)
    total_students = serializers.IntegerField(read_only=True)
    class Meta: model = Assignment; fields = "__all__"; read_only_fields=["id","created_at","class_name","submission_count","total_students"]
    def validate_title(self,v):
        v=v.strip()
        if not v: raise serializers.ValidationError("Assignment title cannot be empty.")
        return v
    def validate_subject(self,v): return v.strip()
    def validate_deadline(self,v):
        if v < date.today(): raise serializers.ValidationError("Deadline cannot be in the past.")
        return v

class SubmissionSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source="student.name", read_only=True)
    roll_number = serializers.CharField(source="student.roll_number", read_only=True)
    assignment_title = serializers.CharField(source="assignment.title", read_only=True)
    class_name = serializers.CharField(source="assignment.class_room.name", read_only=True)
    class Meta: model=Submission; fields="__all__"; read_only_fields=["id","submitted_at","student_name","roll_number","assignment_title","class_name"]
    def validate(self,data):
        assignment=data.get("assignment", getattr(self.instance,"assignment",None)); student=data.get("student", getattr(self.instance,"student",None))
        if assignment and student and assignment.class_room_id and student.class_room_id != assignment.class_room_id:
            raise serializers.ValidationError("Student must belong to the assignment class.")
        return data

class AttendanceSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source="student.name", read_only=True)
    roll_number = serializers.CharField(source="student.roll_number", read_only=True)
    class_name = serializers.CharField(source="class_room.name", read_only=True)
    class Meta: model=Attendance; fields="__all__"; read_only_fields=["id","student_name","roll_number","class_name"]

class AcademicCalendarEventSerializer(serializers.ModelSerializer):
    class Meta: model=AcademicCalendarEvent; fields="__all__"; read_only_fields=["id"]

class TimetableEntrySerializer(serializers.ModelSerializer):
    class_name = serializers.CharField(source="class_room.name", read_only=True)
    class Meta: model=TimetableEntry; fields="__all__"; read_only_fields=["id","class_name"]
