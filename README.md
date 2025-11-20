# Meeting Assistant

A local, secure web application designed to record, transcribe, summarize, and translate meeting minutes. It captures both microphone and system audio, uses WhisperX for transcription, and Ollama for local LLM summarization and translation.

## Features

- **Audio Recording**: Captures Microphone + System Audio (via browser screen share).
- **Transcription**: High-accuracy speech-to-text using **WhisperX**.
- **Summarization**: Generates structured minutes (Date, Attendees, Discussion, Action Items) using **Ollama**.
- **Translation**: Translates minutes to Japanese.
- **Local & Secure**: All processing happens locally on your machine/server.
- **Modern UI**: Built with Next.js and shadcn/ui.

## Prerequisites

- **Python 3.10** (Critical: Python 3.13 is currently incompatible with some AI libraries).
- **Node.js** (v18+ recommended).
- **FFmpeg**: Must be installed and added to system PATH.
- **Ollama**: Installed and running (`ollama serve`).
- **GPU (Optional but Recommended)**: NVIDIA GPU with CUDA support for faster processing.
  - See [GPU Setup Guide](docs/GPU_SETUP.md) for detailed instructions.

## Installation

### 1. Backend Setup

Navigate to the `backend` directory:
```bash
cd backend
```

**Option A: Automated Setup (Windows)**
Run the fix script to install Python 3.10 and set up the environment:
```powershell
.\fix_python_version.bat
```

**Option B: Manual Setup**
1.  Ensure you have Python 3.10 installed.
2.  Create a virtual environment:
    ```bash
    py -3.10 -m venv venv
    .\venv\Scripts\activate
    ```
3.  Install dependencies:
    ```bash
    # For CPU-only (smaller download)
    pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cpu
    pip install git+https://github.com/m-bain/whisperx.git
    pip install -r requirements.txt
    
    # For GPU support (recommended, ~2-3GB download)
    pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cu121
    pip install git+https://github.com/m-bain/whisperx.git
    pip install -r requirements.txt
    ```

**Option C: GPU Setup (Recommended for NVIDIA GPU users)**
Run the GPU setup script for automated installation:
```powershell
.\setup_gpu.bat
```
This will install CUDA-enabled PyTorch and verify GPU detection. See [GPU Setup Guide](docs/GPU_SETUP.md) for details.

### 2. Frontend Setup

Navigate to the `frontend` directory:
```bash
cd frontend
```

Install dependencies:
```bash
npm install
```

## Usage

1.  **Start Ollama**:
    ```bash
    ollama serve
    # In another terminal, pull the model if you haven't:
    ollama pull llama3.2:1b
    ```

2.  **Start Backend**:
    ```powershell
    cd backend
    .\venv\Scripts\activate
    uvicorn main:app --reload --port 8000
    ```

3.  **Start Frontend**:
    ```bash
    cd frontend
    npm run dev
    ```

4.  **Open App**:
    Go to [http://localhost:3000](http://localhost:3000).

5.  **Record Meeting**:
    - Click "New Meeting" -> "Start Recording".
    - **IMPORTANT**: Select the **"System Audio"** tab in the screen share popup to capture speaker audio.

## Configuration

- **Models**: Go to the Settings page to configure Whisper model size (e.g., `tiny`, `large-v2`) and Ollama model names.
- **Prompts**: Customize the summarization prompt in Settings.
- **GPU**: GPU is automatically detected and used if available. To force CPU mode, update the admin config via the API or Settings page.
  - Check GPU status: `curl http://localhost:8000/api/config/gpu-status`
  - See [GPU Setup Guide](docs/GPU_SETUP.md) for advanced configuration.

## Troubleshooting

- **"Could not import module 'Pipeline'"**: This usually means you are using Python 3.13. Please use the `fix_python_version.bat` script to switch to Python 3.10.
- **Audio not recording**: Ensure you granted microphone permissions and selected "System Audio" in the browser dialog.
- **GPU not detected**: Run `python check_deps.py` in the backend directory to verify GPU setup. See [GPU Setup Guide](docs/GPU_SETUP.md) for detailed troubleshooting.
- **Slow transcription**: Consider using GPU acceleration or a smaller Whisper model (e.g., `tiny` instead of `large-v2`).
