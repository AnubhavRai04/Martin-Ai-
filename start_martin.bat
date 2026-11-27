
@echo off
title Martin AI Assistant

cd /d "D:\projects\Martin"

echo ==========================================
echo          MARTIN AI ASSISTANT
echo ==========================================
echo.

if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Martin Python environment not found!
    pause
    exit /b 1
)

echo Starting Martin...
echo.

".venv\Scripts\python.exe" main.py

echo.
echo Martin has stopped.
pause
