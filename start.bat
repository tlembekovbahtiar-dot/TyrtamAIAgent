@echo off
title TyrtamAI - Smart Garden Assistant
echo.
echo  ============================================
echo    TyrtamAI - Smart Garden Assistant
echo  ============================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found!
    echo Install Python from https://python.org
    echo Make sure to check "Add Python to PATH"
    pause
    exit /b 1
)

echo [INFO] Python found!
echo.

REM Install openai using python -m pip (same python that runs the script)
echo [INFO] Installing openai package...
python -m pip install openai
echo.

echo [INFO] Starting TyrtamAI...
echo.
python main.py

if errorlevel 1 (
    echo.
    echo [ERROR] Program crashed.
    pause
)
