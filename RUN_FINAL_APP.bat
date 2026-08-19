@echo off
echo.
echo ========================================
echo   File Fetcher Pro
echo ========================================
echo.
echo Starting application...
echo.

py final_file_fetcher.py

if errorlevel 1 (
    echo.
    echo Error starting application!
    echo.
    echo Make sure dependencies are installed:
    echo   py -m pip install customtkinter paramiko
    echo.
    pause
)
