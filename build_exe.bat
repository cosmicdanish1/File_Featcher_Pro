@echo off
echo.
echo ========================================
echo   Building File Fetcher Pro EXE
echo ========================================
echo.

REM Check if PyInstaller is installed
py -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    py -m pip install pyinstaller
    echo.
)

echo Building executable...
echo This will take 2-3 minutes...
echo.

REM Build the EXE
py -m PyInstaller ^
    --onefile ^
    --windowed ^
    --name "FileFetcherPro" ^
    --icon=NONE ^
    --add-data "final_file_fetcher.py;." ^
    --hidden-import "customtkinter" ^
    --hidden-import "paramiko" ^
    --hidden-import "tkinter" ^
    --hidden-import "threading" ^
    --hidden-import "json" ^
    --hidden-import "pathlib" ^
    --hidden-import "datetime" ^
    --noconsole ^
    final_file_fetcher.py

echo.
echo ========================================
echo   Build Complete!
echo ========================================
echo.

if exist "dist\FileFetcherPro.exe" (
    echo SUCCESS! Your EXE is ready:
    echo.
    echo   Location: dist\FileFetcherPro.exe
    echo   Size: ~25-30 MB
    echo.
    echo You can now:
    echo   1. Test it: dist\FileFetcherPro.exe
    echo   2. Share it with users
    echo   3. No Python needed on their computers!
    echo.
    echo The EXE is standalone and portable.
    echo Just copy and run on any Windows computer.
    echo.
) else (
    echo.
    echo ERROR: Build failed!
    echo Check the error messages above.
    echo.
)

pause
