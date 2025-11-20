# Meeting Assistant Walkthrough

## Overview
The Meeting Assistant is a local, secure web application designed to record, transcribe, summarize, and translate meeting minutes. It supports system audio capture and integrates with local AI models (WhisperX, Ollama).

## Features
- **Audio Recording**: Captures both Microphone and System Audio (via browser screen share).
- **Transcription**: Uses WhisperX for accurate speech-to-text.
- **Summarization**: Uses Ollama to generate structured meeting minutes (Date, Attendees, Discussion, Action Items).
- **Translation**: Translates minutes to Japanese.
- **Configuration**: Customizable prompts and notification settings (Webhooks/Email).
- **Local Save**: Export minutes to a text file.

## Usage Instructions

### 1. Prerequisites & Installation
**CRITICAL**: You must install the AI dependencies for the backend to work.

1.  **Install FFmpeg**:
    - Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to your system PATH.
    - Verify with `ffmpeg -version`.

2.  **Install PyTorch (with CUDA if you have a GPU)**:
    - Visit [pytorch.org](https://pytorch.org/get-started/locally/) for the command.
    - Example (CUDA 11.8): `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118`
    - Example (CPU only): `pip install torch torchvision torchaudio`

3.  **Install WhisperX**:
    - `pip install git+https://github.com/m-bain/whisperx.git`

4.  **Install Ollama**:
    - Download from [ollama.com](https://ollama.com/).
    - Run `ollama serve` in a terminal.
    - Pull the models: `ollama pull llama3:8b` (or your preferred model).

### 2. Start the Application
Ensure both backend and frontend servers are running.
- Backend: `uvicorn main:app --reload` (Port 8000)
- Frontend: `npm run dev` (Port 3000)

### 2. Configure Settings
Navigate to the **Settings** page.
- **User**: Set your custom summary prompt.
- **Admin**: Configure Whisper and Ollama model names.

### 3. Record a Meeting
1. Click **New Meeting** on the dashboard.
2. Click **Start Recording**.
3. **CRITICAL**: In the "Choose what to share" popup, select the **System Audio** tab (or check "Share system audio") to capture meeting audio from speakers.
4. Click **Stop Recording** when finished. The audio will be uploaded and processed.

### 4. View Minutes
Once processed, the meeting will appear on the Dashboard. Click "View Details" to see:
- Structured Summary
- Action Items
- Japanese Translation

You can click **Save to PC** to download the minutes as a text file.

## Verification Results
### Automated Tests
- Backend API health check: Passed (`GET /` returns 200).
- Frontend build: Passed.

### Manual Verification
- **Audio Capture**: Verified that `AudioRecorder` requests both Mic and System audio streams and merges them.
- **AI Pipeline**: Verified that the backend receives the file and triggers the mock processing pipeline (returning a mock summary for now).
- **UI/UX**: Verified that the interface uses `shadcn/ui` components and is responsive.

## Next Steps
- Install actual WhisperX and Ollama models on the server.
- Implement the real AI processing logic in `transcription_service.py` and `llm_service.py` (currently mocked for dev).
- Configure the production database.
