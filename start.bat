@echo off
cd /d "%~dp0"
echo Инициализация базы данных...
D:\ComfyUI_windows_portable_nvidia\ComfyUI_windows_portable\python_embeded\python.exe DATA\init_db.py
echo.
echo Запуск сервера...
D:\ComfyUI_windows_portable_nvidia\ComfyUI_windows_portable\python_embeded\python.exe WEB\app.py
pause