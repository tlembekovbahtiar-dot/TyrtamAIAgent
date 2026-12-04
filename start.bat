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

REM Install openai if not installed
echo [INFO] Installing openai package...
pip install openai --quiet
echo [OK] openai installed!
echo.

echo [INFO] Starting TyrtamAI...
echo.
python main.py

if errorlevel 1 (
    echo.
    echo [ERROR] Program crashed.
    pause
)
