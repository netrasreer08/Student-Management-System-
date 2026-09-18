from datetime import date, timedelta
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campusflow.settings')
import django
django.setup()

from django.utils import timezone
from api.models import *

# Idempotent demo seed: safe to run every time the project starts.
# It adds missing demo records without deleting anything staff has created.

class_specs = [
    ('CSE-A', 'CSE', 1, 'A'),
    ('CSE-B', 'CSE', 1, 'B'),
    ('CSE-C', 'CSE', 2, 'C'),
    ('ECE-A', 'ECE', 1, 'A'),
    ('ECE-B', 'ECE', 2, 'B'),
    ('ECE-C', 'ECE', 3, 'C'),
    ('IT-A', 'IT', 1, 'A'),
    ('IT-B', 'IT', 2, 'B'),
    ('EEE-A', 'EEE', 1, 'A'),
    ('MECH-A', 'Mechanical', 2, 'A'),
]

classes = []
for name, dept, year, section in class_specs:
    c, _ = ClassRoom.objects.get_or_create(
        name=name,
        defaults={'department': dept, 'year': year, 'section': section, 'semester': 'Semester 1'},
    )
    changed = False
    for field, value in [('department', dept), ('year', year), ('section', section), ('semester', 'Semester 1')]:
        if getattr(c, field) != value:
            setattr(c, field, value)
            changed = True
    if changed:
        c.save()
    classes.append(c)

student_names = [
    'Ananya Sharma', 'Rahul Kumar', 'Priya Nair', 'Arjun Raj', 'Meera Srinivasan',
    'Kavin M', 'Nithya R', 'Vishal P', 'Harish Kumar', 'Divya S',
    'Aditya Prakash', 'Sneha R', 'Rohit Menon', 'Keerthana V', 'Sanjay K',
    'Aishwarya P', 'Dinesh R', 'Ishita N', 'Vignesh S', 'Swetha M',
    'Naveen Kumar', 'Pooja R', 'Ajay Krishnan', 'Monisha S', 'Gokul R',
    'Lakshmi V', 'Siddharth A', 'Harini K', 'Manoj P', 'Riya S',
]

students = []
for i, name in enumerate(student_names, start=1):
    c = classes[(i - 1) % len(classes)]
    roll = f'{c.department[:3].upper()}26{c.section}{i:03d}'
    email = f'student{i}@campusflow.edu'
    s, _ = Student.objects.get_or_create(
        email=email,
        defaults={
            'name': name,
            'roll_number': roll,
            'department': c.department,
            'year': c.year,
            'class_room': c,
        },
    )
    students.append(s)

assignment_specs = [
    ('DBMS Mini Project', 'Database Management', 7, 'High', 0),
    ('Python Lab Record', 'Programming', 12, 'Medium', 1),
    ('Digital Electronics Worksheet', 'Digital Electronics', 18, 'Low', 3),
    ('Data Structures Assignment', 'Data Structures', 10, 'High', 2),
    ('Signals and Systems Tutorial', 'Signals and Systems', 15, 'Medium', 4),
    ('Microprocessors Lab Work', 'Microprocessors', 21, 'High', 5),
    ('Web Technology Mini Project', 'Web Technology', 14, 'Medium', 6),
    ('Electrical Machines Record', 'Electrical Machines', 20, 'Low', 8),
    ('Engineering Mechanics Problems', 'Engineering Mechanics', 16, 'Medium', 9),
    ('Computer Networks Worksheet', 'Computer Networks', 25, 'High', 7),
]

today = date.today()
assignments = []
for title, subject, offset, priority, class_index in assignment_specs:
    c = classes[class_index]
    a, _ = Assignment.objects.get_or_create(
        title=title,
        class_room=c,
        defaults={
            'subject': subject,
            'deadline': today + timedelta(days=offset),
            'priority': priority,
        },
    )
    assignments.append(a)

# Create a student-wise submission record for every demo assignment.
for a in assignments:
    for s in Student.objects.filter(class_room=a.class_room):
        status = 'Submitted' if (s.id + a.id) % 3 != 0 else 'Not Submitted'
        submission, created = Submission.objects.get_or_create(
            assignment=a,
            student=s,
            defaults={
                'status': status,
                'file_name': f'{s.roll_number}_submission.pdf' if status == 'Submitted' else '',
                'submitted_at': timezone.now() if status == 'Submitted' else None,
            },
        )
        if not created and submission.status == 'Not Submitted' and status == 'Submitted':
            submission.status = status
            submission.file_name = f'{s.roll_number}_submission.pdf'
            submission.submitted_at = timezone.now()
            submission.save(update_fields=['status', 'file_name', 'submitted_at'])

# Today's attendance for all demo students, with a visible mix of Present/Absent.
for s in students:
    Attendance.objects.get_or_create(
        date=today,
        class_room=s.class_room,
        student=s,
        defaults={'status': 'Absent' if s.id % 5 == 0 else 'Present'},
    )


# Department-wide demo timetable: 5 days x 8 periods.
# Every class in a department receives the same starting timetable; staff can edit it later.
timetable_subjects = {
    'CSE': ['Programming', 'Data Structures', 'DBMS', 'Mathematics', 'Computer Networks', 'Python Lab', 'Web Technology', 'Library'],
    'ECE': ['Circuit Theory', 'Digital Electronics', 'Signals & Systems', 'Mathematics', 'Electronic Devices', 'Microprocessors', 'Communication Systems', 'Lab'],
    'IT': ['Programming', 'Data Structures', 'Database Systems', 'Mathematics', 'Web Technology', 'Computer Networks', 'Python Lab', 'Library'],
    'EEE': ['Circuit Theory', 'Electrical Machines', 'Power Systems', 'Mathematics', 'Control Systems', 'Power Electronics', 'Measurements', 'Lab'],
    'Mechanical': ['Engineering Mechanics', 'Thermodynamics', 'Manufacturing', 'Mathematics', 'Fluid Mechanics', 'Machine Design', 'Materials', 'Workshop'],
}
timetable_faculty = ['Dr. Priya', 'Dr. Arun', 'Dr. Meena', 'Dr. Karthik', 'Dr. Divya', 'Dr. Rahul', 'Dr. Anitha', 'Dr. Suresh']
timetable_days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
for c in classes:
    subjects = timetable_subjects.get(c.department, timetable_subjects['CSE'])
    for day_index, day_name in enumerate(timetable_days):
        for slot in range(1, 9):
            subject = subjects[(slot - 1 + day_index) % len(subjects)]
            TimetableEntry.objects.get_or_create(
                class_room=c, day=day_name, slot=slot,
                defaults={
                    'subject': subject,
                    'faculty': timetable_faculty[(slot - 1 + day_index) % len(timetable_faculty)],
                    'room': f'AB-{200 + slot}',
                },
            )

# Academic calendar matching the supplied reference structure.
start = date(2026, 7, 21)
end = date(2026, 12, 7)
extra_holidays = {
    date(2026, 8, 15): 'Independence Day',
    date(2026, 8, 27): 'Vinayagar Chathurthi',
    date(2026, 9, 14): 'Vinayagar Chathurthi Holiday',
    date(2026, 10, 2): 'Gandhi Jayanti',
    date(2026, 10, 20): 'Festival Holiday',
    date(2026, 11, 9): 'Institution Holiday',
    date(2026, 11, 25): 'Academic Holiday',
    date(2026, 12, 1): 'Institution Holiday',
}

d = start
while d <= end:
    is_holiday = d.weekday() >= 5 or d in extra_holidays
    status = 'Holiday' if is_holiday else 'Working day'
    week = f'Wk {((d - start).days // 7) + 1}'
    day_order = '-' if is_holiday else f'Day {d.weekday() + 1}'
    remarks = extra_holidays.get(
        d,
        'Saturday' if d.weekday() == 5 else 'Sunday' if d.weekday() == 6 else '-',
    )
    AcademicCalendarEvent.objects.update_or_create(
        date=d,
        defaults={
            'day': d.strftime('%A'),
            'status': status,
            'week': week,
            'day_order': day_order,
            'remarks': remarks,
        },
    )
    d += timedelta(days=1)

print(
    f'Demo data ready: {ClassRoom.objects.count()} classes, '
    f'{Student.objects.count()} students, {Assignment.objects.count()} assignments, '
    f'{Submission.objects.count()} submission records, and {Attendance.objects.count()} attendance records.'
)
