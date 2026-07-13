@echo off
setlocal
cd /d "%~dp0\.."
py -3.11 --version >nul 2>nul || (echo Python 3.11 not found & exit /b 1)
if exist venv rmdir /s /q venv
py -3.11 -m venv venv || exit /b 1
set "PY=venv\Scripts\python.exe"
"%PY%" -m pip install --upgrade pip || exit /b 1
"%PY%" -m pip install -r requirements.txt -c constraints.txt || exit /b 1
"%PY%" -m pytest -q || exit /b 1
echo READY
pause
