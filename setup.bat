@echo off
title Statera - Setup
echo ========================================================
echo   Setting up Statera Legal Metrology on this Laptop
echo ========================================================
echo.

:: Check for Python
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Python is not found in PATH!
    echo Please install Python 3.10+ from python.org and check "Add python.exe to PATH".
    pause
    exit /b 1
)

:: Check for Node.js
where npm >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Node.js / npm is not found in PATH!
    echo Please install Node.js 18+ from nodejs.org.
    pause
    exit /b 1
)

echo [1/3] Installing Flask backend dependencies...
cd /d "%~dp0Backend"
pip install Flask Flask-Cors Flask-SQLAlchemy python-dotenv Werkzeug opencv-python-headless numpy
python seed_rules.py

echo.
echo [2/3] Installing FastAPI OCR backend dependencies...
cd /d "%~dp0statera-legalmet-project\backend"
pip install fastapi "uvicorn[standard]" python-multipart opencv-python-headless

echo.
echo [3/3] Installing Next.js frontend dependencies...
cd /d "%~dp0statera-legalmet-project"
call npm install

echo.
echo ========================================================
echo   Setup Complete!
echo   You can now double-click "start.bat" to run everything.
echo ========================================================
pause
