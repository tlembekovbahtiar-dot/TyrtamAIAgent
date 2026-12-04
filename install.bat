@echo off
chcp 65001 >nul
title TyrtamAI - Установка
echo.
echo  ╔══════════════════════════════════════════╗
echo  ║   🌱 TyrtamAI - Установка зависимостей  ║
echo  ╚══════════════════════════════════════════╝
echo.

REM Проверка Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ОШИБКА] Python не найден!
    echo.
    echo Скачайте Python с https://python.org/downloads/
    echo ВАЖНО: При установке отметьте "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

echo [INFO] Python найден!
echo.

REM Создание виртуального окружения
echo [INFO] Создание виртуального окружения...
if exist "venv" (
    echo [INFO] Виртуальное окружение уже существует.
) else (
    python -m venv venv
    echo [OK] Виртуальное окружение создано.
)

REM Активация и установка
echo [INFO] Установка зависимостей...
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo  ╔══════════════════════════════════════════╗
echo  ║   ✅ Установка завершена успешно!        ║
echo  ║   Запустите start.bat для работы.        ║
echo  ╚══════════════════════════════════════════╝
echo.
pause
