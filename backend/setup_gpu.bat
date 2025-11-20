@echo off
echo ================================================
echo GPU Setup for Meeting Assistant
echo ================================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo ERROR: Virtual environment not found!
    echo Please run fix_python_version.bat first to create the virtual environment.
    pause
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo ================================================
echo Installing CUDA-enabled PyTorch
echo ================================================
echo This will install PyTorch with CUDA 12.1 support
echo Package size: ~2-3 GB
echo.
pause

REM Install CUDA-enabled PyTorch
echo Installing PyTorch with CUDA support...
pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cu121

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Failed to install CUDA-enabled PyTorch
    echo.
    echo Trying CPU version as fallback...
    pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cpu
)

echo.
echo ================================================
echo Installing other dependencies...
echo ================================================
pip install -r requirements.txt

echo.
echo ================================================
echo Running GPU diagnostics...
echo ================================================
python check_deps.py

echo.
echo ================================================
echo GPU Setup Complete!
echo ================================================
echo.
echo Next steps:
echo 1. Check the output above to verify GPU is detected
echo 2. If GPU is not detected, ensure you have:
echo    - NVIDIA GPU with CUDA support
echo    - Latest NVIDIA drivers installed
echo    - CUDA Toolkit 12.1 or compatible version
echo.
echo 3. Start the backend server:
echo    uvicorn main:app --reload --port 8000
echo.
pause
