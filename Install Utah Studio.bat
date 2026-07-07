@echo off
echo Installing Utah Studio (one time)...
cd /d "%~dp0host"
py -m pip install -e ".[studio]"
if errorlevel 1 (
  echo.
  echo Install failed. Install Python 3.10+ from https://www.python.org/
  pause
  exit /b 1
)
echo.
echo Done! Double-click "Start Utah Studio.bat"
pause
