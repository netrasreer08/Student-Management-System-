from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import *
router=DefaultRouter()
router.register("classes",ClassRoomViewSet,basename="class")
router.register("students",StudentViewSet,basename="student")
router.register("assignments",AssignmentViewSet,basename="assignment")
router.register("submissions",SubmissionViewSet,basename="submission")
router.register("attendance",AttendanceViewSet,basename="attendance")
router.register("calendar",AcademicCalendarViewSet,basename="calendar")
router.register("timetable",TimetableViewSet,basename="timetable")
urlpatterns=[path("",include(router.urls))]
