@echo off
echo ========================================
echo Quick Install - Essential Packages Only
echo ========================================
echo.
echo This will install only the essential packages
echo needed to run the website (FastAPI + Uvicorn).
echo.
echo For full installation, use INSTALL_DEPENDENCIES.bat
echo.
pause

cd /d "%~dp0"

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found!
    pause
    exit /b 1
)

REM Create venv if needed
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Installing essential packages...
echo.

pip install --upgrade pip
pip install fastapi uvicorn[standard] pydantic pyyaml python-multipart

echo.
echo ========================================
echo Essential packages installed!
echo ========================================
echo.
echo You can now test the backend with QUICK_FIX.bat
echo.
echo Note: For full functionality, install all dependencies:
echo   INSTALL_DEPENDENCIES.bat
echo.
pause

