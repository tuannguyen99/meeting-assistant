@echo off
echo Downgrading WhisperX...

call venv\Scripts\activate

echo 1. Uninstalling current WhisperX...
pip uninstall -y whisperx

echo 2. Installing WhisperX v3.1.1 (Known stable version)...
pip install git+https://github.com/m-bain/whisperx.git@v3.1.1

echo 3. Verifying dependencies...
pip install "numpy<2.0" pandas nltk

echo.
echo Downgrade complete. Please run check_deps.py.
pause
