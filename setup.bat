@echo off
setlocal

echo Creating virtual environment...
python -m venv venv

echo Activating environment...
call venv\Scripts\activate.bat

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing dependencies...
pip install -r requirements.txt

if not exist database mkdir database

echo.
echo Environment ready.
echo.
echo To activate:
echo     venv\Scripts\activate
echo.
pause