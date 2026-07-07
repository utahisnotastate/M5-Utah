@echo off
REM UTAH-FORGE DEPLOYMENT CONSOLE launcher
cd /d "%~dp0.."

set "PY=py"
set "PYW=pyw"
if exist ".venv\Scripts\python.exe" (
  set "PY=.venv\Scripts\python.exe"
  set "PYW=.venv\Scripts\pythonw.exe"
)

echo [UTAH-FORGE] Verifying system dependencies...
"%PY%" -c "import serial, requests" 2>nul
if errorlevel 1 (
  echo [UTAH-FORGE] Installing required packages: pyserial, requests...
  "%PY%" -m pip install pyserial requests
  if errorlevel 1 (
    echo [ERROR] Failed to install dependencies. Please run manually:
    echo   pip install pyserial requests
    pause
    exit /b 1
  )
)

echo [UTAH-FORGE] Launching Sovereign Deployment Console...
start "" "%PYW%" "utah_forge.py"
