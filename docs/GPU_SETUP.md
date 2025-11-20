# GPU Setup Guide for Meeting Assistant

This guide will help you set up GPU acceleration for WhisperX transcription and Ollama LLM inference.

## Prerequisites

### Hardware Requirements
- **NVIDIA GPU** with CUDA support (Compute Capability 3.5 or higher)
- **Minimum 4GB VRAM** recommended (8GB+ for larger models)
- **Windows 10/11** with latest updates

### Software Requirements
- **NVIDIA Graphics Driver** (version 525.60.11 or newer)
  - Download from: https://www.nvidia.com/download/index.aspx
- **CUDA Toolkit 12.1** (optional, PyTorch includes CUDA runtime)
  - Download from: https://developer.nvidia.com/cuda-downloads
- **Python 3.10** (already installed if you followed the main setup)

## Quick Setup

### Option 1: Automated Setup (Recommended)

1. Navigate to the backend directory:
   ```powershell
   cd backend
   ```

2. Run the GPU setup script:
   ```powershell
   .\setup_gpu.bat
   ```

3. The script will:
   - Install CUDA-enabled PyTorch (~2-3 GB download)
   - Install all dependencies
   - Run GPU diagnostics
   - Display GPU information

### Option 2: Manual Setup

1. Activate your virtual environment:
   ```powershell
   cd backend
   .\venv\Scripts\activate
   ```

2. Install CUDA-enabled PyTorch:
   ```powershell
   pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cu121
   ```

3. Install other dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

4. Verify GPU is detected:
   ```powershell
   python check_deps.py
   ```

## Verifying GPU Setup

### Check GPU Detection

Run the dependency checker:
```powershell
cd backend
.\venv\Scripts\activate
python check_deps.py
```

Expected output (with GPU):
```
PyTorch Version: 2.3.1+cu121
CUDA Available: True
CUDA Version: 12.1
Number of GPUs: 1

GPU 0:
  Name: NVIDIA GeForce RTX 3060
  Total Memory: 12.00 GB
  Compute Capability: 8.6
  Multi-Processors: 28

==================================================
GPU Configuration Status
==================================================
Device: cuda
Compute Type: float16
Batch Size: 16
GPU Available: Yes
==================================================
```

### Check GPU Usage During Transcription

1. Start the backend server:
   ```powershell
   uvicorn main:app --reload --port 8000
   ```

2. In another terminal, monitor GPU usage:
   ```powershell
   nvidia-smi -l 1
   ```
   This will update GPU stats every second.

3. Upload and process an audio file through the web interface

4. You should see GPU utilization increase during transcription

### Check API GPU Status

Query the GPU status endpoint:
```powershell
curl http://localhost:8000/api/config/gpu-status
```

Expected response:
```json
{
  "gpu_enabled": true,
  "force_cpu": false,
  "current_device": "cuda",
  "compute_type": "float16",
  "batch_size": 16,
  "gpu_info": {
    "available": true,
    "device_count": 1,
    "devices": [...]
  }
}
```

## Configuration

### Environment Variables

Create a `.env` file in the project root (copy from `.env.example`):

```bash
# Force CPU mode (even if GPU is available)
FORCE_CPU=false

# Use GPU if available
USE_GPU=true

# Specify which GPUs to use (optional)
# CUDA_VISIBLE_DEVICES=0
```

### API Configuration

You can also configure GPU settings through the API:

```powershell
# Force CPU mode
curl -X POST http://localhost:8000/api/config/admin -H "Content-Type: application/json" -d "{\"force_cpu\": true}"

# Enable GPU mode
curl -X POST http://localhost:8000/api/config/admin -H "Content-Type: application/json" -d "{\"force_cpu\": false}"
```

## Performance Benchmarks

Typical performance improvements with GPU vs CPU:

| Model Size | CPU Time | GPU Time | Speedup |
|------------|----------|----------|---------|
| tiny       | 30s      | 8s       | 3.75x   |
| base       | 60s      | 12s      | 5.0x    |
| small      | 120s     | 18s      | 6.67x   |
| medium     | 300s     | 35s      | 8.57x   |
| large-v2   | 600s     | 60s      | 10.0x   |

*Benchmarks based on 5-minute audio file. Actual performance varies by hardware.*

## Troubleshooting

### GPU Not Detected

**Problem**: `CUDA Available: False` even though you have an NVIDIA GPU

**Solutions**:
1. Update NVIDIA drivers to the latest version
2. Verify GPU is CUDA-capable:
   ```powershell
   nvidia-smi
   ```
3. Reinstall PyTorch with CUDA:
   ```powershell
   pip uninstall torch torchvision torchaudio
   pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cu121
   ```

### Out of Memory Errors

**Problem**: `CUDA out of memory` during transcription

**Solutions**:
1. Use a smaller model (e.g., `tiny` instead of `large-v2`)
2. Reduce batch size in admin config
3. Close other GPU-intensive applications
4. Force CPU mode for large files:
   ```powershell
   curl -X POST http://localhost:8000/api/config/admin -H "Content-Type: application/json" -d "{\"force_cpu\": true}"
   ```

### Slow Performance on GPU

**Problem**: GPU transcription is slower than expected

**Solutions**:
1. Check GPU utilization with `nvidia-smi`
2. Ensure you're using `float16` compute type (automatic on GPU)
3. Increase batch size for better GPU utilization
4. Close background applications using GPU
5. Check GPU temperature (thermal throttling can reduce performance)

### CUDA Version Mismatch

**Problem**: PyTorch CUDA version doesn't match system CUDA

**Solution**: PyTorch includes its own CUDA runtime, so system CUDA version doesn't need to match exactly. As long as your NVIDIA driver supports CUDA 12.1+, it should work.

### Ollama Not Using GPU

**Problem**: Ollama is not utilizing GPU

**Solutions**:
1. Verify Ollama is installed correctly:
   ```powershell
   ollama --version
   ```
2. Check Ollama is running:
   ```powershell
   ollama ps
   ```
3. Ollama automatically uses GPU if available. Check Ollama logs for GPU detection
4. Ensure no other application is monopolizing the GPU

## Advanced Configuration

### Using Multiple GPUs

If you have multiple GPUs, specify which to use:

```bash
# Use only GPU 0
CUDA_VISIBLE_DEVICES=0

# Use GPUs 0 and 1
CUDA_VISIBLE_DEVICES=0,1
```

### Mixed CPU/GPU Workflow

For optimal resource usage:
- Use GPU for transcription (WhisperX)
- Use CPU for LLM if GPU memory is limited
- Configure via admin API or environment variables

### Monitoring GPU Usage

Install GPU monitoring tools:
```powershell
# Real-time monitoring
nvidia-smi -l 1

# Detailed stats
nvidia-smi --query-gpu=timestamp,name,utilization.gpu,utilization.memory,memory.total,memory.used,memory.free --format=csv -l 1
```

## Best Practices

1. **Start Small**: Test with `tiny` model first to verify GPU works
2. **Monitor Resources**: Keep an eye on GPU memory usage
3. **Batch Processing**: Process multiple files sequentially to keep GPU utilized
4. **Temperature**: Ensure adequate cooling for sustained GPU usage
5. **Power Settings**: Set Windows power plan to "High Performance"
6. **Driver Updates**: Keep NVIDIA drivers up to date for best performance

## Getting Help

If you encounter issues:
1. Run `python check_deps.py` and share the output
2. Check backend logs for error messages
3. Verify GPU works with other applications
4. Consult NVIDIA documentation for driver/CUDA issues

## Additional Resources

- [NVIDIA CUDA Installation Guide](https://docs.nvidia.com/cuda/cuda-installation-guide-microsoft-windows/)
- [PyTorch CUDA Documentation](https://pytorch.org/docs/stable/cuda.html)
- [WhisperX GitHub](https://github.com/m-bain/whisperx)
- [Ollama Documentation](https://github.com/ollama/ollama)
