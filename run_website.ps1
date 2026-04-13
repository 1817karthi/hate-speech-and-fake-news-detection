# Quick Start Script for Graph-Augmented Hate & Fake News Detection Website
# Run this script to start both backend and frontend

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Graph-Augmented Hate & Fake News Detection" -ForegroundColor Cyan
Write-Host "Website Startup Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
if (-not (Test-Path ".venv")) {
    Write-Host "Creating Python virtual environment..." -ForegroundColor Yellow
    python -m venv .venv
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1

# Check if backend dependencies are installed
Write-Host "Checking backend dependencies..." -ForegroundColor Yellow
$backendReq = "backend\requirements.txt"
if (Test-Path $backendReq) {
    Write-Host "Backend requirements.txt found." -ForegroundColor Green
} else {
    Write-Host "ERROR: backend\requirements.txt not found!" -ForegroundColor Red
    exit 1
}

# Check if frontend node_modules exists
Write-Host "Checking frontend dependencies..." -ForegroundColor Yellow
if (-not (Test-Path "frontend\node_modules")) {
    Write-Host "Frontend dependencies not installed. Installing now..." -ForegroundColor Yellow
    Set-Location frontend
    npm install
    Set-Location ..
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting Backend API Server..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Backend will run on: http://localhost:8000" -ForegroundColor Green
Write-Host "API Docs: http://localhost:8000/docs" -ForegroundColor Green
Write-Host ""
Write-Host "Press Ctrl+C in this window to stop the backend." -ForegroundColor Yellow
Write-Host ""

# Start backend in background
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; .\.venv\Scripts\Activate.ps1; cd backend; python .\uvicorn_run.py" -WindowStyle Normal

# Wait a bit for backend to start
Start-Sleep -Seconds 3

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting Frontend React App..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Frontend will run on: http://localhost:5173" -ForegroundColor Green
Write-Host ""
Write-Host "Press Ctrl+C in this window to stop the frontend." -ForegroundColor Yellow
Write-Host ""

# Start frontend in background
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\frontend'; npm run dev" -WindowStyle Normal

# Wait for frontend to start
Start-Sleep -Seconds 8

Write-Host ""
Write-Host "Opening website in browser..." -ForegroundColor Green
Start-Sleep -Seconds 2

# Open browser automatically
Start-Process "http://localhost:5173"

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Website Started Successfully!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Backend: http://localhost:8000" -ForegroundColor Yellow
Write-Host "Frontend: http://localhost:5173" -ForegroundColor Yellow
Write-Host ""
Write-Host "Two windows should be open:" -ForegroundColor Cyan
Write-Host "  - Backend API Server" -ForegroundColor White
Write-Host "  - Frontend React App" -ForegroundColor White
Write-Host ""
Write-Host "Browser should open automatically." -ForegroundColor Green
Write-Host "If not, go to: http://localhost:5173" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press any key to exit this script (servers will keep running)..." -ForegroundColor Cyan
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

