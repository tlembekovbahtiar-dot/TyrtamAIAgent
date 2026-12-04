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

echo [INFO] Installing dependencies...
python -m pip install openai
echo.
echo  ============================================
echo    Installation complete!
echo    Run start.bat to launch the program.
echo  ============================================
echo.
pause
