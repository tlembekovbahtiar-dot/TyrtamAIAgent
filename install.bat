@echo off
title TyrtamAI - Installation
echo.
echo  ============================================
echo    TyrtamAI - Installing Dependencies
echo  ============================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found!
    echo.
    echo Download Python from https://python.org/downloads/
    echo IMPORTANT: Check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [INFO] Python found!
echo.

REM Create virtual environment
echo [INFO] Creating virtual environment...
if exist "venv" (
    echo [INFO] Virtual environment already exists.
) else (
    python -m venv venv
    echo [OK] Virtual environment created.
)

REM Activate and install
echo [INFO] Installing dependencies...
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo  ============================================
echo    Installation complete!
echo    Run start.bat to launch the program.
echo  ============================================
echo.
pause
