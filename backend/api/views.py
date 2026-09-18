from django.db.models import Count, Q
from django.utils import timezone
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import *
from .serializers import *

class ClassRoomViewSet(viewsets.ModelViewSet):
    queryset=ClassRoom.objects.annotate(student_count=Count("students", distinct=True), assignment_count=Count("assignments", distinct=True))
    serializer_class=ClassRoomSerializer
    filter_backends=[SearchFilter,OrderingFilter]; search_fields=["name","department","section"]; ordering_fields=["name","department","year"]

class StudentViewSet(viewsets.ModelViewSet):
    queryset=Student.objects.select_related("class_room").all(); serializer_class=StudentSerializer
    filter_backends=[SearchFilter,OrderingFilter]; search_fields=["name","roll_number","email","department","class_room__name"]; ordering_fields=["name","year","created_at"]

class AssignmentViewSet(viewsets.ModelViewSet):
    queryset=Assignment.objects.select_related("class_room").annotate(submission_count=Count("submissions", filter=Q(submissions__status="Submitted"), distinct=True), total_students=Count("class_room__students", distinct=True)); serializer_class=AssignmentSerializer
    filter_backends=[SearchFilter,OrderingFilter]; search_fields=["title","subject","class_room__name"]; ordering_fields=["deadline","priority","created_at"]

class SubmissionViewSet(viewsets.ModelViewSet):
    queryset=Submission.objects.select_related("student","assignment","assignment__class_room").all(); serializer_class=SubmissionSerializer
    filter_backends=[SearchFilter,OrderingFilter]; search_fields=["student__name","student__roll_number","assignment__title","status"]; ordering_fields=["submitted_at","student__name"]
    def perform_update(self, serializer):
        obj=serializer.save()
        if obj.status=="Submitted" and not obj.submitted_at: obj.submitted_at=timezone.now(); obj.save(update_fields=["submitted_at"])
    def perform_create(self, serializer):
        obj=serializer.save()
        if obj.status=="Submitted": obj.submitted_at=timezone.now(); obj.save(update_fields=["submitted_at"])

class AttendanceViewSet(viewsets.ModelViewSet):
    queryset=Attendance.objects.select_related("student","class_room").all(); serializer_class=AttendanceSerializer
    filter_backends=[SearchFilter,OrderingFilter]; search_fields=["student__name","student__roll_number","class_room__name","status"]; ordering_fields=["date"]

class AcademicCalendarViewSet(viewsets.ModelViewSet):
    queryset=AcademicCalendarEvent.objects.all(); serializer_class=AcademicCalendarEventSerializer
    ordering_fields=["date"]; filter_backends=[OrderingFilter]; ordering=["date"]

class TimetableViewSet(viewsets.ModelViewSet):
    queryset=TimetableEntry.objects.select_related("class_room").all(); serializer_class=TimetableEntrySerializer
    filter_backends=[SearchFilter,OrderingFilter]; search_fields=["day","subject","faculty","class_room__name"]; ordering_fields=["slot","day"]
