# CampusFlow — Staff College Management System

CampusFlow is a working college staff workspace for managing classes, students, attendance, assignments, student-wise submissions, timetables and an academic calendar.

## 🌐 Live Demo

[Open CampusFlow Website](https://student-management-system-bydl5l3w8-netra-86d4.vercel.app/)

## What is included

- **Staff sign-in** with a demo email/password gate.
- **Classes** — add, edit and delete classes/sections by department and year.
- **Students** — add, edit, delete and assign students to classes.
- **Class workspace** — inside a class, staff can see the student list, mark Present/Absent, and see each student's assignment submission count.
- **Assignments** — staff create an assignment for a class. There is deliberately **no Pending/Completed field on the assignment itself**. Submission state belongs to each student.
- **Submissions** — staff can view every student in an assignment's class and see Submitted/Not Submitted individually. Students also have a simple submission portal where they can upload a file.
- **Attendance** — mark Present/Absent for each student and date.
- **Timetable** — 5 working days × 8 periods. Classes in the same department share the same timetable. Demo periods are pre-filled, and staff can edit/delete/add entries; changes are synchronized across that department.
- **Academic Calendar** — day-wise table with date, day, status, week, day order and remarks, matching the structure shown in the supplied reference image.
- **Dashboard** — connected counts and recent assignment information.

## Demo staff account

Email: `staff@campusflow.edu`  
Password: `Campus@123`

This is a demo credential for the academic project, not production authentication.

## Windows: easiest way to run

1. Extract the `CampusFlow` folder.
2. Make sure **Python 3.12+** and **Node.js LTS** are installed.
3. Double-click **`START_ALL_WINDOWS.bat`**.
4. Open **http://localhost:5173/** if the browser does not open automatically.
5. Sign in using the demo credentials above.

The start script checks Python and Node.js, installs dependencies when needed, runs Django migrations, checks the project, seeds demo data including a 5-day × 8-period timetable, starts both servers, waits for the frontend to become reachable, and only then opens the browser. The servers bind to 127.0.0.1 for reliable Windows localhost access.

### If you previously saw `no such table: api_classroom`

That means the database migrations had not been applied. Use **`RESET_DEMO_WINDOWS.bat`** once. It recreates the demo SQLite database, applies all migrations and seeds clean sample data. Then use `START_ALL_WINDOWS.bat` normally.

## Important workflow

**Class → Students → Assignment → Student-wise Submission**

For attendance:

**Class → Attendance → choose date → Present/Absent**

For timetable:

**Timetable → choose class → Add slot**

For calendar:

**Academic Calendar → Add day / edit existing day**

## Technology

Frontend: React + Vite + Lucide icons  
Backend: Django + Django REST Framework  
Database: SQLite


### If the browser says "localhost refused to connect"
Use `START_ALL_WINDOWS.bat` and keep both server windows open. The launcher waits for Vite before opening the browser. If it still fails, the frontend terminal will show the exact Node/Vite error.

## 🛠️ Technologies Used

- **Frontend:** React.js, Vite, JavaScript, CSS
- **Backend:** Python, Django, Django REST Framework
- **Database:** PostgreSQL (Supabase)
- **Deployment:** Vercel (Frontend), Render (Backend)
- **Version Control:** Git and GitHub
