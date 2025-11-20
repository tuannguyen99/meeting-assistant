from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime
from db import minutes_db, recordings_db
from services.transcription_service import TranscriptionService
from services.llm_service import LLMService
from services.translation_service import TranslationService
from api.endpoints.config import admin_config, user_config

router = APIRouter()

class MeetingMinute(BaseModel):
    id: str
    date: str
    attendees: List[str]
    discussion: str
    action_items: List[str]
    japanese_translation: Optional[str] = None
    status: str = "processing" # processing, completed, failed

def process_meeting_task(file_id: str, minute_id: str):
    try:
        print(f"Starting processing for file {file_id}...")
        
        # 1. Get file path
        if file_id not in recordings_db:
            print(f"File {file_id} not found in DB")
            minutes_db[minute_id].status = "failed"
            minutes_db[minute_id].discussion = "Error: Audio file not found."
            return
            
        file_path = recordings_db[file_id]["path"]
        
        # 2. Transcribe
        print("Transcribing...")
        # Instantiate services with current config
        # Get GPU settings from admin config
        force_cpu = admin_config.get("force_cpu", False)
        device = "cpu" if force_cpu else None  # None means auto-detect
        
        transcriber = TranscriptionService(
            model_size=admin_config.get("whisper_model", "tiny"),
            device=device
        )
        transcript_result = transcriber.transcribe(file_path)
        
        full_text = ""
        speakers = set()
        for segment in transcript_result["segments"]:
            full_text += f"{segment['speaker']}: {segment['text']}\n"
            speakers.add(segment['speaker'])
            
        print("Transcription complete.")
        
        # 3. Summarize
        print("Summarizing...")
        llm = LLMService(model=admin_config.get("ollama_model", "llama3:8b"))
        summary_prompt = user_config["prompts"].get("summary", "Summarize the meeting.")
        summary_text = llm.summarize(full_text, summary_prompt)
        
        # Parse summary (Naive parsing for demo - assumes LLM follows format)
        # In production, use structured output or better parsing
        discussion = summary_text
        action_items = [] # Extract from text if possible
        
        print("Summarization complete.")

        # 4. Translate
        print("Translating...")
        translator = TranslationService(model=admin_config.get("ollama_model", "llama3:8b"))
        translation = translator.translate(summary_text)
        print("Translation complete.")

        # 5. Update DB
        minutes_db[minute_id].discussion = discussion
        minutes_db[minute_id].attendees = list(speakers)
        minutes_db[minute_id].japanese_translation = translation
        minutes_db[minute_id].status = "completed"
        
        print(f"Processing complete for minute {minute_id}")

    except Exception as e:
        print(f"Error processing meeting: {e}")
        minutes_db[minute_id].status = "failed"
        minutes_db[minute_id].discussion = f"Error: {str(e)}"

@router.get("/", response_model=List[MeetingMinute])
async def get_minutes():
    return list(minutes_db.values())

@router.get("/{minute_id}", response_model=MeetingMinute)
async def get_minute(minute_id: str):
    if minute_id not in minutes_db:
        raise HTTPException(status_code=404, detail="Minute not found")
    return minutes_db[minute_id]

@router.post("/process/{file_id}")
async def process_meeting(file_id: str, background_tasks: BackgroundTasks):
    if file_id not in recordings_db:
        raise HTTPException(status_code=404, detail="Recording not found")

    minute_id = str(uuid.uuid4())
    
    # Create initial entry
    new_minute = MeetingMinute(
        id=minute_id,
        date=datetime.now().strftime("%Y-%m-%d %H:%M"),
        attendees=[],
        discussion="Processing...",
        action_items=[],
        japanese_translation=None,
        status="processing"
    )
    minutes_db[minute_id] = new_minute
    
    # Add background task
    background_tasks.add_task(process_meeting_task, file_id, minute_id)
    
    return {"status": "processing_started", "minute_id": minute_id}
