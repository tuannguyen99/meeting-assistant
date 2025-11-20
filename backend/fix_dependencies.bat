@echo off
echo Fixing dependencies...

call venv\Scripts\activate

echo 1. Downgrading Numpy to <2.0 (Numpy 2.0 breaks many libraries)...
pip install "numpy<2.0"

echo 2. Downgrading Transformers to 4.46.0 (Stable version)...
pip install transformers==4.46.0

echo 3. Ensuring Tokenizers is compatible...
pip install tokenizers==0.20.1

echo 4. Re-installing WhisperX to ensure compatibility...
pip install git+https://github.com/m-bain/whisperx.git --no-deps

echo.
echo Dependency fix complete.
echo Please run the check_deps.py script again to verify.
pause
