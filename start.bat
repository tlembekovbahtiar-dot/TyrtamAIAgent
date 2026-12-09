@echo off
chcp 65001 >nul
title Запуск TyrtamAI

echo Проверка виртуального окружения...
if not exist "venv" (
    echo Создание виртуального окружения Python...
    python -m venv venv
)

echo Активация окружения и установка зависимостей...
call venv\Scripts\activate.bat
pip install -q -r requirements.txt

echo Запуск TyrtamAI...
start "" pythonw app.py
exit