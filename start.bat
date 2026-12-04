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

REM Check virtual environment
if not exist "venv" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
    echo [INFO] Installing dependencies...
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
    echo [OK] Installation complete!
    echo.
) else (
    call venv\Scripts\activate.bat
)

echo [INFO] Starting TyrtamAI...
echo.
python main.py

if errorlevel 1 (
    echo.
    echo [ERROR] Program crashed.
    pause
)
