@echo off
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Python non trovato. Scaricando...\
    powershell -Command "Invoke-WebRequest -Uri https://www.python.org/ftp/python/3.12.5/python-3.12.5-amd64.exe -OutFile python-installer.exe"
    start /wait python-installer.exe /quiet InstallAllUsers=1 PrependPath=1
    del python-installer.exe
)
python "%~dp0tuo_programma.py"
pause
