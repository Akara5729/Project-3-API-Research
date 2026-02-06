@echo off
echo ==============================
echo   Stopping Backend Server
echo ==============================
echo.

echo Searching for backend process...

REM Find and kill uvicorn process on port 8080
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8080 ^| findstr LISTENING') do (
    echo Found process PID: %%a
    taskkill /F /PID %%a 2>nul
    if %errorlevel%==0 (
        echo ✓ Backend stopped successfully!
    ) else (
        echo ! Failed to stop process
    )
)

REM Also kill any python uvicorn processes
for /f "tokens=2" %%a in ('tasklist ^| findstr "python.exe"') do (
    tasklist /FI "PID eq %%a" | findstr "uvicorn" >nul
    if %errorlevel%==0 (
        echo Stopping Python/Uvicorn process: %%a
        taskkill /F /PID %%a 2>nul
    )
)

echo.
echo Done!
pause
