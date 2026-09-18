@echo off
setlocal
cd /d "%~dp0frontend"
where node >nul 2>&1 || (echo Node.js is not installed or not in PATH.&pause&exit /b 1)
if not exist node_modules (call npm install || (echo npm install failed.&pause&exit /b 1))
call npm run dev -- --host 127.0.0.1
endlocal
