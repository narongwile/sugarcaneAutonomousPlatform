@echo off
REM Simple Windows build script
REM Run this on Windows to build the executables

echo ========================================
echo Building Sugarcane Weighbridge System
echo ========================================
echo.

REM Check Python
python --version
if errorlevel 1 (
    echo Error: Python not found!
    pause
    exit /b 1
)

REM Install PyInstaller if needed
echo Installing PyInstaller...
python -m pip install pyinstaller

REM Create directories
if not exist "dist" mkdir dist
if not exist "build" mkdir build
if not exist "logs" mkdir logs
if not exist "data" mkdir data
if not exist "captures" mkdir captures

REM Build main server (using spec file - recommended)
echo.
echo Building main server executable...
if exist "SugarcaneWeighbridge.spec" (
    python -m PyInstaller --clean --noconfirm SugarcaneWeighbridge.spec
) else (
    echo Using fallback build method...
    python -m PyInstaller --clean --noconfirm --name SugarcaneWeighbridge --onefile --console ^
        --add-data "frontend;frontend" ^
        --add-data "config;config" ^
        --add-data "schema.sql;." ^
        --hidden-import uvicorn.lifespan.on ^
        --hidden-import uvicorn.lifespan.off ^
        --hidden-import fastapi ^
        --hidden-import pydantic ^
        main.py
)

REM Build GUI (using spec file - recommended)
echo.
echo Building GUI executable...
if exist "EmployeeGUI.spec" (
    python -m PyInstaller --clean --noconfirm EmployeeGUI.spec
) else (
    echo Using fallback build method...
    python -m PyInstaller --clean --noconfirm --name EmployeeGUI --onefile --windowed ^
        --hidden-import tkinter ^
        --hidden-import requests ^
        --hidden-import websocket ^
        gui\employee_gui.py
)

echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.
echo Executables are in the 'dist' folder:
echo   - SugarcaneWeighbridge.exe
echo   - EmployeeGUI.exe
echo.
pause

