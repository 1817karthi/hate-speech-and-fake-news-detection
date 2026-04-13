@echo off
echo ========================================
echo QUICK FIX - Testing Backend
echo ========================================
echo.

cd /d "%~dp0"

REM Check if venv exists
if not exist ".venv" (
    echo Virtual environment not found!
    echo.
    echo Please run INSTALL_DEPENDENCIES.bat first
    echo OR run this command:
    echo   python -m venv .venv
    echo   .venv\Scripts\activate
    echo   cd backend
    echo   pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

REM Activate venv
call .venv\Scripts\activate.bat

REM Check if uvicorn is installed
python -c "import uvicorn" >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: uvicorn is not installed!
    echo.
    echo Installing essential packages...
    pip install fastapi uvicorn[standard] pydantic pyyaml
    echo.
    echo If you want all dependencies, run:
    echo   INSTALL_DEPENDENCIES.bat
    echo.
)

echo.
echo Testing backend startup...
echo.

REM Test backend
python backend\start_server.py

pause

