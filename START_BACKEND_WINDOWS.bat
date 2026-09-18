@echo off
setlocal
set "ROOT=%~dp0"
cd /d "%ROOT%backend"
where python >nul 2>&1 || (echo Python is not installed or not in PATH.&pause&exit /b 1)
if not exist venv\Scripts\activate.bat python -m venv venv
call venv\Scripts\activate.bat
python -m pip install -r requirements.txt || (echo Dependency installation failed.&pause&exit /b 1)
python manage.py migrate || (echo Migration failed.&pause&exit /b 1)
python manage.py check || (echo Django check failed.&pause&exit /b 1)
python seed_demo.py || (echo Demo data setup failed.&pause&exit /b 1)
python manage.py runserver 127.0.0.1:8000
endlocal
