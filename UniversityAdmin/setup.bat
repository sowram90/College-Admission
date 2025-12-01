@echo off
REM University Admin System - Setup Script for Windows

echo ========================================
echo University Admin System - Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/4] Python found. Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo [2/4] Creating database...
python -c "from web.app import app, db; app.app_context().push(); db.create_all(); print('Database created successfully')"
if errorlevel 1 (
    echo Error: Failed to create database
    pause
    exit /b 1
)

echo [3/4] Setup complete!
echo.
echo [4/4] Starting University Admin System...
echo.
echo Server will start at: http://localhost:5010
echo Press CTRL+C to stop the server
echo.
timeout /t 2

python run.py

pause
