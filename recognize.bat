@echo off
cd /d "%~dp0"

if not exist venv\Scripts\python.exe (
    echo Please run setup.bat first.
    pause
    exit /b 1
)

if "%~1"=="" (
    echo Drag a photo and drop it onto recognize.bat
    pause
    exit /b 1
)

venv\Scripts\python recognize.py %*
echo.
pause
