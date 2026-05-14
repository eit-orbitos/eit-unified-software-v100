@echo off
setlocal
cd /d "%~dp0"
echo Starting EIT Unified Software V100.1 Launcher...
echo.
echo Safety mode:
echo - NO_WINDOWS_REGISTRY_EDIT
echo - NO_DRIVER_INSTALL
echo - NO_ADMIN_REQUIRED
echo - NO_HARDWARE_ACTION
echo - NO_FIRMWARE_ACTION
echo.
python launcher\eit_launcher.py
if errorlevel 1 (
  echo.
  echo Python launcher failed. Make sure Python 3.10+ is installed.
  echo You can also run: python launcher\eit_launcher.py
  pause
)
endlocal
