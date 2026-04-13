@echo off
echo ========================================
echo Graph-Augmented Hate & Fake News Detection
echo Starting Website...
echo ========================================
echo.

REM Change to project directory
cd /d "%~dp0"

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating Python virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check if backend dependencies are installed
if not exist "backend\requirements.txt" (
    echo ERROR: backend\requirements.txt not found!
    pause
    exit /b 1
)

REM Check if frontend dependencies are installed
if not exist "frontend\node_modules" (
    echo Installing frontend dependencies...
    cd frontend
    call npm install
    cd ..
)

echo.
echo ========================================
echo Starting Backend API Server...
echo ========================================
echo.

REM Start backend in a new window (using the more reliable start_server.py)
start "Backend API Server" cmd /k "cd /d %~dp0 && call .venv\Scripts\activate.bat && python backend\start_server.py"

REM Wait for backend to start
timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo Starting Frontend React App...
echo ========================================
echo.

REM Start frontend in a new window
start "Frontend React App" cmd /k "cd /d %~dp0\frontend && npm run dev"

REM Wait a bit for frontend to start
timeout /t 8 /nobreak >nul

echo.
echo Opening website in browser...
echo.

REM Open browser automatically
start http://localhost:5173

echo.
echo ========================================
echo Website is starting!
echo ========================================
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:5173
echo.
echo Two windows opened:
echo - Backend API Server (keep it running)
echo - Frontend React App (keep it running)
echo.
echo Browser should open automatically.
echo If not, go to: http://localhost:5173
echo.
echo Press any key to close this window (servers will keep running)...
pause >nul

