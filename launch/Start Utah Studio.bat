@echo off
cd /d "%~dp0.."
if not exist "host\utah_flux\unified_studio.py" (
  echo Utah Studio files missing.
  pause
  exit /b 1
)
py -m pip install -e "host[studio]" -q 2>nul
start "" pyw "%~dp0unified_studio_launcher.pyw"
