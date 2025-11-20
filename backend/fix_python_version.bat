@echo off
echo ===================================================
echo CRITICAL ERROR: Python 3.13 is NOT compatible with AI libraries yet.
echo We need to install Python 3.10.
echo ===================================================

echo.
echo 1. Installing Python 3.10 using Winget...
winget install -e --id Python.Python.3.10
if %errorlevel% neq 0 (
    echo Failed to install Python 3.10 via winget.
    echo Please manually install it from: https://www.python.org/ftp/python/3.10.11/python-3.10.11-amd64.exe
    echo IMPORTANT: Check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo.
echo 2. Deleting old virtual environment...
rmdir /s /q venv

echo.
echo 3. Creating new virtual environment with Python 3.10...
REM Try to find the newly installed python 3.10
py -3.10 -m venv venv
if %errorlevel% neq 0 (
    echo Could not find Python 3.10 launcher. Trying default python...
    python -m venv venv
)

echo.
echo 4. Installing dependencies...
call venv\Scripts\activate
python -m pip install --upgrade pip
pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cpu
pip install git+https://github.com/m-bain/whisperx.git
pip install -r requirements.txt

echo.
echo Setup complete!
echo Please restart your backend server:
echo venv\Scripts\activate
echo uvicorn main:app --reload --port 8000
pause
