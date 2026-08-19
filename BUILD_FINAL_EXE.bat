@echo off
echo.
echo ========================================
echo   Building File Fetcher Pro EXE
echo ========================================
echo.

echo Step 1: Installing PyInstaller...
py -m pip install pyinstaller

echo.
echo Step 2: Building executable...
echo This will take a few minutes...
echo.

py -m PyInstaller ^
    --onefile ^
    --windowed ^
    --name "FileFetcherPro" ^
    --icon=NONE ^
    --hidden-import=paramiko ^
    --hidden-import=customtkinter ^
    final_file_fetcher.py

echo.
echo ========================================
echo   Build Complete!
echo ========================================
echo.
echo Your executable is ready:
echo   dist\FileFetcherPro.exe
echo.
echo File size: ~25-30 MB
echo.
echo You can now:
echo   1. Test it: dist\FileFetcherPro.exe
echo   2. Share it with others
echo   3. No Python needed to run!
echo.
echo Features included:
echo   - Save/Load Profiles
echo   - Connect to servers
echo   - Browse files
echo   - Download files
echo   - Upload files
echo   - Activity logs
echo.
pause
