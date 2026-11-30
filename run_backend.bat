@echo off
title Smart Agriculture Assistant - Backend Server
echo ========================================================
echo   Starting Smart Agriculture Assistant Backend Server
echo ========================================================
echo.
cd /d "%~dp0backend"
if exist "venv\Scripts\python.exe" (
    venv\Scripts\python.exe app.py
) else (
    python app.py
)
pause
