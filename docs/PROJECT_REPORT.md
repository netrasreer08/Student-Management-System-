# CampusFlow — Mini Web Application Report

## 1. Title
**CampusFlow — Staff College Management System (CRUD-Based Web Application)**

## 2. Purpose
CampusFlow is a web application intended for college staff/faculty. It provides one workspace for managing classes, student records, attendance, academic assignments, student-wise submissions, academic calendar entries and class timetables.

## 3. Main users
**Primary user:** college staff/faculty.

Students are represented as class members whose attendance and assignment submission status are managed by staff. The submission module provides a clear student-wise workflow so one student's completion does not mark the entire assignment as completed.

## 4. Modules
1. **Staff Login** — demo staff credentials protect the management workspace.
2. **Classes** — create and maintain department/year/section classes; a class contains its students.
3. **Students** — CRUD records and assign each student to a class.
4. **Attendance** — choose a class and date, then mark every student Present or Absent.
5. **Assignments** — create assignments for a selected class with title, subject, deadline and priority. There is deliberately no assignment-wide Pending/Completed field; status is tracked per student.
6. **Submissions** — choose an assignment and view every student in its class. Staff can record Submitted/Not Submitted, file name and remarks.
7. **Student Submission Portal** — students can open the portal from the sign-in screen, select their assignment and name, upload their work, and receive a submission confirmation.
8. **Academic Calendar** — day-wise academic calendar modeled on the college-style table: date, day, status, week, day order and remarks.
9. **Timetable** — separate timetable for each class/department. Staff add and edit their own slots, subject, faculty and room; no fixed periods are inserted by default.

## 5. CRUD implementation
- Create: POST requests create records.
- Read: GET requests retrieve records.
- Update: PATCH requests edit records.
- Delete: DELETE requests remove records.

## 6. Technology
- HTML/CSS/JavaScript through React
- React + Vite frontend
- Django REST Framework backend
- SQLite database
- REST API for frontend-backend integration

## 7. Validation
- Required fields are checked in forms.
- Student roll numbers and email addresses are unique.
- Student year is restricted to 1–4.
- Assignment deadlines cannot be in the past.
- Submission students must belong to the assignment class.
- Attendance has one record per student/class/date.
- Timetable has one entry per class/day/slot.

## 8. Demonstration flow
1. Sign in as staff.
2. Open Classes and create/select a class.
3. Add students and assign them to the class.
4. Open Attendance and mark Present/Absent.
5. Create an assignment for the class.
6. Open Student Submission Portal to upload a demo file, then return to staff Submissions to see the student status.
7. Open Submissions to verify the student-wise record.
8. Open Academic Calendar and edit a date.
9. Open Timetable, select a class and add timetable slots.
9. Return to Dashboard to view connected totals.

## 9. Demo credentials
Email: `staff@campusflow.edu`
Password: `Campus@123`
