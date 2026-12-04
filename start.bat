@echo off
chcp 65001 >nul
title TyrtamAI - Умный помощник садовода
echo.
echo  ╔══════════════════════════════════════════╗
echo  ║   🌱 TyrtamAI - Умный помощник садовода ║
echo  ╚══════════════════════════════════════════╝
echo.

REM Проверка наличия Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ОШИБКА] Python не найден!
    echo Установите Python с https://python.org
    echo При установке отметьте "Add Python to PATH"
    pause
    exit /b 1
)

REM Проверка установки зависимостей
if not exist "venv" (
    echo [INFO] Создаю виртуальное окружение...
    python -m venv venv
    echo [INFO] Установка зависимостей...
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
    echo [OK] Установка завершена!
    echo.
) else (
    call venv\Scripts\activate.bat
)

echo [INFO] Запуск TyrtamAI...
echo.
python main.py

if errorlevel 1 (
    echo.
    echo [ОШИБКА] Программа завершилась с ошибкой.
    pause
)
