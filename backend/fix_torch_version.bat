@echo off
echo Fixing PyTorch versions...

call venv\Scripts\activate

echo 1. Uninstalling existing torch packages...
pip uninstall -y torch torchvision torchaudio

echo 2. Installing compatible versions (Torch 2.3.1 + Torchvision 0.18.1)...
REM Using --force-reinstall to ensure we get the clean versions
pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cpu --force-reinstall

echo 3. Verifying installation...
python -c "import torch; import torchvision; print(f'Torch: {torch.__version__}'); print(f'Vision: {torchvision.__version__}')"

echo.
echo Fix complete. Please run check_deps.py again.
pause
