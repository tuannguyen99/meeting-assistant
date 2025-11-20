import sys
print(f"Python Version: {sys.version}")

try:
    import torch
    print(f"\nPyTorch Version: {torch.__version__}")
    print(f"CUDA Available: {torch.cuda.is_available()}")
    
    if torch.cuda.is_available():
        print(f"CUDA Version: {torch.version.cuda}")
        print(f"cuDNN Version: {torch.backends.cudnn.version()}")
        print(f"Number of GPUs: {torch.cuda.device_count()}")
        
        for i in range(torch.cuda.device_count()):
            print(f"\nGPU {i}:")
            print(f"  Name: {torch.cuda.get_device_name(i)}")
            props = torch.cuda.get_device_properties(i)
            print(f"  Total Memory: {props.total_memory / 1024**3:.2f} GB")
            print(f"  Compute Capability: {props.major}.{props.minor}")
            print(f"  Multi-Processors: {props.multi_processor_count}")
    else:
        print("No CUDA GPU detected - running in CPU mode")
        
except ImportError as e:
    print(f"Failed to import torch: {e}")

try:
    import whisperx
    print("\nWhisperX imported successfully.")
except ImportError as e:
    print(f"\nFailed to import whisperx: {e}")
except Exception as e:
    print(f"\nError importing whisperx: {e}")

try:
    from transformers import pipeline
    print("Transformers pipeline imported successfully.")
except ImportError as e:
    print(f"Failed to import transformers: {e}")
except Exception as e:
    print(f"Error importing transformers: {e}")

# Test GPU configuration
try:
    from config import get_app_config, print_gpu_status
    print("\n")
    print_gpu_status()
except Exception as e:
    print(f"\nError loading config: {e}")
