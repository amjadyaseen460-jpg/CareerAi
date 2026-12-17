@echo off
setlocal
cd /d "%~dp0"
title CareerAI Launcher
echo ==========================================
echo             CareerAI Launcher
echo ==========================================
where py >nul 2>nul
if %errorlevel%==0 (
  set "PY=py -3"
) else (
  where python >nul 2>nul
  if errorlevel 1 (
    echo ERROR: Python was not found. Install Python 3.11 or 3.12 from python.org.
    pause
    exit /b 1
  )
  set "PY=python"
)
if not exist ".venv\Scripts\python.exe" (
  echo Creating virtual environment...
  %PY% -m venv .venv
  if errorlevel 1 (echo ERROR: Could not create virtual environment.& pause & exit /b 1)
)
call ".venv\Scripts\activate.bat"
echo Checking dependencies...
python -m pip install --disable-pip-version-check -r requirements.txt
if errorlevel 1 (echo ERROR: Dependency installation failed. Check internet connection.& pause & exit /b 1)
if not exist "data" mkdir data
if not exist "uploads" mkdir uploads
if not exist "reports" mkdir reports
echo Starting CareerAI...
python -m streamlit run app.py
if errorlevel 1 (echo CareerAI stopped with an error.& pause)
endlocal
