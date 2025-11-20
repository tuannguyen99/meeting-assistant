@echo off
setlocal

echo Checking for Python...
REM Use 'py' launcher which is reliable on Windows
set PYTHON_CMD=py

%PYTHON_CMD% --version
if %errorlevel% neq 0 (
    echo 'py' launcher not found. Trying 'python'...
    set PYTHON_CMD=python
    %PYTHON_CMD% --version
    if %errorlevel% neq 0 (
        echo Python not found. Please install Python from python.org.
        pause
        exit /b 1
    )
)

echo Creating virtual environment...
if exist venv (
    echo Virtual environment exists.
) else (
    %PYTHON_CMD% -m venv venv
    if %errorlevel% neq 0 (
        echo Failed to create venv.
        pause
        exit /b 1
    )
)

echo Activating virtual environment...
call venv\Scripts\activate

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing PyTorch (Latest CPU)...
REM Python 3.13 requires newer PyTorch. Letting pip resolve the version.
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

echo Installing WhisperX...
REM WhisperX might have loose dependencies, let's try installing it.
REM If it fails due to torch version, we might need to force it.
pip install git+https://github.com/m-bain/whisperx.git

echo Installing other dependencies...
pip install -r requirements.txt

echo.
echo Setup complete!
echo To run the server:
echo 1. venv\Scripts\activate
echo 2. uvicorn main:app --reload --port 8000
pause
