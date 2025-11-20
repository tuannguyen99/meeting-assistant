# Meeting Assistant Implementation Plan

## Goal Description
Create a local, secure meeting assistant application that records audio (mic + system), transcribes it using WhisperX, summarizes it using a local LLM (Ollama), translates it to Japanese (also via Ollama), and distributes minutes via Email or Webhook.

**Development Phase (Current)**: 
- Support 1-2 concurrent users.
- Run AI models (WhisperX, Ollama) on **CPU**.
- Use small models for testing (e.g., Whisper `tiny`, Ollama `llama3:8b`).
- Focus on functional correctness.

**Production Phase (Target)**:
- Support up to 50 concurrent users.
- Leverage Nvidia GTX 4060Ti for acceleration.
- Admin configurable models for WhisperX and Ollama.

## User Review Required
> [!IMPORTANT]
> **System Audio Capture**: Capturing system audio from a web browser requires the user to select the "System Audio" tab (or checkbox) in the browser's native "Share Screen" / "Choose what to share" dialog. This is a browser security feature.

> [!NOTE]
> **CPU Performance**: Running WhisperX and Ollama on CPU will be significantly slower than GPU. Real-time processing might not be possible; we will implement an asynchronous queue system (Celery/Redis) to handle this gracefully.

## Proposed Changes

### Backend (Python/FastAPI)
#### [NEW] [main.py](file:///C:/Users/Admin/Desktop/ai/meeting-assistant/backend/main.py)
- Entry point for FastAPI.
- Setup CORS, Static files.

#### [NEW] [api](file:///C:/Users/Admin/Desktop/ai/meeting-assistant/backend/api)
- `endpoints/recording.py`: Handle audio file uploads.
- `endpoints/minutes.py`: Retrieve and manage meeting minutes.
- `endpoints/config.py`: Manage user configurations (webhooks/emails, **custom prompts**) and Admin configurations (WhisperX/Ollama models).

#### [NEW] [services](file:///C:/Users/Admin/Desktop/ai/meeting-assistant/backend/services)
- `audio_service.py`: Logic to handle audio files.
- `transcription_service.py`: Wrapper around WhisperX (configurable model size).
- `llm_service.py`: Wrapper around Ollama for summarization (configurable model, custom prompts).
- `translation_service.py`: Logic for EN->JP translation using Ollama.
- `notification_service.py`: Email and Webhook dispatchers.

### Frontend (Next.js)
> [!TIP]
> **UI/UX Design**: The interface will be modern and intuitive.
> - **Styling**: TailwindCSS (via `shadcn/ui` or similar) for a clean, professional look.
> - **Theme**: Light/Dark mode support.
> - **Responsiveness**: Fully responsive design.
> - **Interactivity**: Real-time status updates for recording and processing.

#### [NEW] [app](file:///C:/Users/Admin/Desktop/ai/meeting-assistant/frontend/app)
- `page.tsx`: Dashboard (Create Meeting button, List of past meetings).
- `record/page.tsx`: Recording interface using MediaStream API.
- `config/page.tsx`: Configuration form (User: Prompts, Webhooks; Admin: Models).
- `minutes/[id]/page.tsx`: View meeting minutes (Option to "Save to Local PC").

#### [NEW] [components](file:///C:/Users/Admin/Desktop/ai/meeting-assistant/frontend/components)
- `AudioRecorder.tsx`: Component to handle Mic + System audio capture.
- `MinutesView.tsx`: Display minutes with sections.

## Verification Plan

### Automated Tests
- **Backend Tests**: `pytest` for API endpoints (mocking AI services).
- **Frontend Tests**: Basic rendering tests.

### Manual Verification
1.  **Audio Recording**:
    - Open app in browser.
    - Click "Start Recording".
    - Select "System Audio" in screen share.
    - Verify audio file is created on backend.
2.  **Transcription & Summary**:
    - Upload a sample audio file (or record short clip).
    - Verify transcript is generated.
    - Verify summary is generated with correct sections.
3.  **Notification**:
    - Configure a test webhook (e.g., webhook.site).
    - Finish a meeting.
    - Verify webhook is triggered.
