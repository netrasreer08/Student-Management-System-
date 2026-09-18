@echo off
setlocal
set "ROOT=%~dp0"

where python >nul 2>&1
if errorlevel 1 (
  echo Python was not found. Install Python 3.12+ and try again.
  pause
  exit /b 1
)
where node >nul 2>&1
if errorlevel 1 (
  echo Node.js was not found. Install Node.js LTS and try again.
  pause
  exit /b 1
)

start "CampusFlow Backend" cmd /k "cd /d "%ROOT%backend" && if not exist venv\Scripts\activate.bat python -m venv venv && call venv\Scripts\activate.bat && python -m pip install -r requirements.txt && python manage.py migrate && python manage.py check && python seed_demo.py && python manage.py runserver 127.0.0.1:8000"
start "CampusFlow Frontend" cmd /k "cd /d "%ROOT%frontend" && if not exist node_modules (call npm install) && call npm run dev -- --host 127.0.0.1"

echo.
echo CampusFlow is starting...
echo Waiting for the frontend at http://127.0.0.1:5173/
powershell -NoProfile -ExecutionPolicy Bypass -Command "$deadline=(Get-Date).AddSeconds(120); do { try { $r=Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5173/ -TimeoutSec 2; if($r.StatusCode -ge 200){ exit 0 } } catch {}; Start-Sleep -Seconds 1 } while((Get-Date) -lt $deadline); exit 1"
if errorlevel 1 (
  echo.
  echo The frontend did not start within 120 seconds.
  echo Check the 'CampusFlow Frontend' terminal for the exact error.
  pause
  exit /b 1
)
start "" "http://127.0.0.1:5173/"
endlocal
