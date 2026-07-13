@echo off
setlocal
cd /d "%~dp0\.."
if not exist "venv\Scripts\python.exe" (echo Run scripts\bootstrap_env.bat first & exit /b 1)
"venv\Scripts\python.exe" -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
