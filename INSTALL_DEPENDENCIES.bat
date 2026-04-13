@echo off
echo ========================================
echo Installing Backend Dependencies
echo ========================================
echo.

cd /d "%~dp0"

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python 3.10+ from python.org
    pause
    exit /b 1
)

echo Python found!
python --version
echo.

REM Create virtual environment if it doesn't exist
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment!
        pause
        exit /b 1
    )
    echo Virtual environment created.
) else (
    echo Virtual environment already exists.
)

echo.
echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo ========================================
echo Installing backend dependencies...
echo This may take 5-10 minutes...
echo ========================================
echo.

cd backend
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Some packages failed to install!
    echo.
    echo Trying to install essential packages individually...
    echo.
    pip install fastapi uvicorn[standard] pydantic pyyaml
    echo.
    echo If errors persist, you may need to install PyTorch separately.
    echo Visit: https://pytorch.org/get-started/locally/
) else (
    echo.
    echo ========================================
    echo SUCCESS: All dependencies installed!
    echo ========================================
)

cd ..
echo.
echo ========================================
echo Installing frontend dependencies...
echo ========================================
echo.

cd frontend
if not exist "node_modules" (
    call npm install
) else (
    echo Frontend dependencies already installed.
)

cd ..
echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo You can now run:
echo   - QUICK_FIX.bat (to test backend)
echo   - Open Website.bat (to start full website)
echo.
pause

