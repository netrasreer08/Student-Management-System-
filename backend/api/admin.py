from django.contrib import admin
from .models import (
    AcademicCalendarEvent,
    Assignment,
    Attendance,
    ClassRoom,
    Student,
    Submission,
    TimetableEntry,
)


@admin.register(ClassRoom)
class ClassRoomAdmin(admin.ModelAdmin):
    list_display = ("name", "department", "year", "section", "semester")
    search_fields = ("name", "department", "section")
    list_filter = ("department", "year", "semester")


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "roll_number", "email", "department", "year", "class_room")
    search_fields = ("name", "roll_number", "email")
    list_filter = ("department", "year")


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    # Assignment status is intentionally NOT stored here. Completion is tracked
    # separately for each student through Submission.
    list_display = ("title", "subject", "deadline", "priority", "class_room")
    search_fields = ("title", "subject")
    list_filter = ("priority",)


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ("assignment", "student", "status", "submitted_at", "file_name")
    search_fields = ("assignment__title", "student__name", "student__roll_number", "file_name")
    list_filter = ("status",)


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("date", "class_room", "student", "status")
    search_fields = ("student__name", "student__roll_number", "class_room__name")
    list_filter = ("date", "status")


@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = ("class_room", "day", "slot", "subject", "faculty", "room")
    search_fields = ("class_room__name", "subject", "faculty", "room")
    list_filter = ("day",)


@admin.register(AcademicCalendarEvent)
class AcademicCalendarEventAdmin(admin.ModelAdmin):
    list_display = ("date", "day", "status", "week", "day_order", "remarks")
    search_fields = ("remarks", "week", "day_order")
    list_filter = ("status",)
