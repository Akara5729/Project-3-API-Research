@echo off
echo ==============================
echo   AI Token Research System
echo   Starting Backend + Browser
echo ==============================
echo.

REM Activate virtual environment
call .venv\Scripts\activate.bat

echo Checking for port conflicts...
netstat -ano | findstr :8080 >nul
if %errorlevel%==0 (
    echo WARNING: Port 8080 already in use!
    echo Killing existing process...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8080') do (
        taskkill /F /PID %%a 2>nul
    )
    timeout /t 2 /nobreak >nul
)

echo Starting backend server on port 8080...
echo.

REM Start backend server (WITHOUT /B so CTRL+C works!)
start "AI Token Research Backend" cmd /c "python -m uvicorn backend.main:app --host 0.0.0.0 --port 8080 --reload"

REM Wait for server to start
timeout /t 3 /nobreak >nul

echo Opening browser...
start http://localhost:8080

echo.
echo ==============================
echo   Backend: http://localhost:8080
echo   To stop: Run .\stop.bat
echo ==============================
echo.
echo Backend running in separate window.
echo You can close THIS window safely.
echo.

pause
