@echo off
setlocal
set ROOT=%~dp0
cd /d "%ROOT%backend"
if not exist venv\Scripts\activate.bat (
  python -m venv venv
)
call venv\Scripts\activate.bat
python -m pip install -r requirements.txt
if exist db.sqlite3 del /q db.sqlite3
if exist media\submissions rmdir /s /q media\submissions
python manage.py migrate
python seed_demo.py
start "CampusFlow Backend" cmd /k "cd /d %ROOT%backend && call venv\Scripts\activate.bat && python manage.py runserver 127.0.0.1:8000"
cd /d "%ROOT%frontend"
if not exist node_modules npm install
start "CampusFlow Frontend" cmd /k "cd /d %ROOT%frontend && npm run dev -- --host localhost"
timeout /t 3 >nul
start http://localhost:5173/
endlocal
