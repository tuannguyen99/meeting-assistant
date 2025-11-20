import sys
print(f"Python Version: {sys.version}")

try:
    import torch
    print(f"PyTorch Version: {torch.__version__}")
    print(f"CUDA Available: {torch.cuda.is_available()}")
except ImportError as e:
    print(f"Failed to import torch: {e}")

try:
    import whisperx
    print("WhisperX imported successfully.")
except ImportError as e:
    print(f"Failed to import whisperx: {e}")
except Exception as e:
    print(f"Error importing whisperx: {e}")

try:
    from transformers import pipeline
    print("Transformers pipeline imported successfully.")
except ImportError as e:
    print(f"Failed to import transformers: {e}")
except Exception as e:
    print(f"Error importing transformers: {e}")
