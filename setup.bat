@echo off
cd /d "%~dp0"

echo [1/3] Checking Python...
python -c "import sys, struct; sys.exit(not ((3, 11) <= sys.version_info[:2] <= (3, 14) and struct.calcsize('P') == 8))"
if errorlevel 1 (
    echo.
    echo ERROR: Python 3.11 to 3.14, 64-bit, was not found.
    echo Install it as described in README.md, step 1, then run setup.bat again.
    pause
    exit /b 1
)

echo [2/3] Installing libraries, this takes a few minutes...
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERROR: Installation failed. Check the internet connection and run setup.bat again.
    pause
    exit /b 1
)

echo [3/3] Checking the installation...
venv\Scripts\python -c "import cv2, onnxruntime, insightface"
if errorlevel 1 (
    echo.
    echo ERROR: The libraries cannot start. Install the Microsoft Visual C++ package from
    echo https://aka.ms/vs/17/release/vc_redist.x64.exe then run setup.bat again.
    pause
    exit /b 1
)

if not exist dataset mkdir dataset

echo.
echo DONE. Put photos in the dataset folder, then double-click build.bat
pause
