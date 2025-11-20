@echo off
echo Force installing dependencies...

call venv\Scripts\activate

echo 1. Cleaning up...
pip uninstall -y whisperx torch torchvision torchaudio numpy transformers

echo 2. Installing PyTorch 2.3.1 (Stable CPU)...
pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cpu

echo 3. Installing WhisperX (No Dependencies to bypass conflict checks)...
pip install git+https://github.com/m-bain/whisperx.git --no-deps

echo 4. Manually installing WhisperX dependencies (Compatible versions)...
REM Numpy < 2.0 is safer for Numba/WhisperX legacy support
pip install "numpy<2.0" 
pip install faster-whisper
pip install "transformers==4.46.0"
pip install pandas nltk setuptools
pip install -r requirements.txt

echo.
echo Force install complete.
echo Please run check_deps.py to verify.
pause
