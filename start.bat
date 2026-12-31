@echo off
title Statera - Server Launcher
echo ========================================================
echo   Starting Statera Legal Metrology Services
echo ========================================================
echo.

echo [1/3] Starting Flask Compliance Backend (Port 5000)...
start "Statera - Flask Backend (:5000)" cmd /k "cd /d "%~dp0Backend" && python app.py"

echo [2/3] Starting FastAPI OCR Backend (Port 8000)...
start "Statera - FastAPI OCR (:8000)" cmd /k "cd /d "%~dp0statera-legalmet-project\backend" && python -m uvicorn main:app --host 0.0.0.0 --port 8000"

echo [3/3] Starting Next.js Frontend (Port 3000)...
start "Statera - Next.js Frontend (:3000)" cmd /k "cd /d "%~dp0statera-legalmet-project" && npm run dev"

echo.
echo All 3 services have been started in separate terminal windows!
echo Opening http://localhost:3000 in your browser...
echo.

ping -n 4 127.0.0.1 >nul
start http://localhost:3000
