from django.db import models

class ClassRoom(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=80)
    year = models.PositiveSmallIntegerField()
    section = models.CharField(max_length=20, blank=True, default="A")
    semester = models.CharField(max_length=30, default="Semester 1")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["department", "year", "name"]
    def __str__(self):
        return f"{self.name} - {self.department} {self.year}" 

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=30, unique=True)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=80)
    year = models.PositiveSmallIntegerField()
    class_room = models.ForeignKey(ClassRoom, null=True, blank=True, on_delete=models.SET_NULL, related_name="students")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["name"]
    def __str__(self):
        return f"{self.name} ({self.roll_number})"

class Assignment(models.Model):
    PRIORITIES = [("Low", "Low"), ("Medium", "Medium"), ("High", "High")]
    title = models.CharField(max_length=150)
    subject = models.CharField(max_length=100)
    deadline = models.DateField()
    priority = models.CharField(max_length=10, choices=PRIORITIES, default="Medium")
    class_room = models.ForeignKey(ClassRoom, null=True, blank=True, on_delete=models.CASCADE, related_name="assignments")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["deadline", "-created_at"]
    def __str__(self): return self.title

class Submission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name="submissions")
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="submissions")
    status = models.CharField(max_length=20, choices=[("Submitted","Submitted"),("Not Submitted","Not Submitted")], default="Not Submitted")
    submitted_at = models.DateTimeField(null=True, blank=True)
    file_name = models.CharField(max_length=255, blank=True)
    file = models.FileField(upload_to='submissions/', blank=True, null=True)
    remarks = models.CharField(max_length=255, blank=True)
    class Meta:
        ordering = ["student__name"]
        constraints = [models.UniqueConstraint(fields=["assignment", "student"], name="unique_assignment_student")]

class Attendance(models.Model):
    PRESENT = "Present"; ABSENT = "Absent"
    date = models.DateField()
    class_room = models.ForeignKey(ClassRoom, on_delete=models.CASCADE, related_name="attendance")
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attendance")
    status = models.CharField(max_length=10, choices=[(PRESENT,PRESENT),(ABSENT,ABSENT)], default=PRESENT)
    class Meta:
        ordering = ["-date", "student__name"]
        constraints = [models.UniqueConstraint(fields=["date", "class_room", "student"], name="unique_daily_attendance")]

class AcademicCalendarEvent(models.Model):
    date = models.DateField(unique=True)
    day = models.CharField(max_length=20)
    status = models.CharField(max_length=30, choices=[("Working day","Working day"),("Holiday","Holiday")], default="Working day")
    week = models.CharField(max_length=20, default="Week 1")
    day_order = models.CharField(max_length=20, blank=True, default="-")
    remarks = models.CharField(max_length=200, blank=True, default="-")
    class Meta: ordering = ["date"]

class TimetableEntry(models.Model):
    DAYS = [(x,x) for x in ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]]
    class_room = models.ForeignKey(ClassRoom, on_delete=models.CASCADE, related_name="timetable")
    day = models.CharField(max_length=20, choices=DAYS)
    slot = models.PositiveSmallIntegerField()
    subject = models.CharField(max_length=100, blank=True)
    faculty = models.CharField(max_length=100, blank=True)
    room = models.CharField(max_length=50, blank=True)
    class Meta:
        ordering = ["class_room", "slot", "day"]
        constraints = [models.UniqueConstraint(fields=["class_room","day","slot"], name="unique_timetable_slot")]
