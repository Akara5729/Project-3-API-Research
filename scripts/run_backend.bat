@echo off
echo ==============================
echo   Starting Backend Server
echo   Port: 8080
echo ==============================
echo.

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Start FastAPI server
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8080 --reload

pause
