from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict

router = APIRouter()

# In-memory storage for demo purposes. In production, use a database.
user_config = {
    "prompts": {
        "summary": "Summarize the following meeting transcript into Date, Attendees, Discussion, and Action Items.",
    },
    "webhooks": [],
    "emails": []
}

admin_config = {
    "whisper_model": "tiny",
    "ollama_model": "llama3.2:1b"
}

class UserConfigUpdate(BaseModel):
    prompts: Optional[Dict[str, str]] = None
    webhooks: Optional[list[str]] = None
    emails: Optional[list[str]] = None

class AdminConfigUpdate(BaseModel):
    whisper_model: Optional[str] = None
    ollama_model: Optional[str] = None

@router.get("/user")
async def get_user_config():
    return user_config

@router.post("/user")
async def update_user_config(config: UserConfigUpdate):
    if config.prompts:
        user_config["prompts"].update(config.prompts)
    if config.webhooks is not None:
        user_config["webhooks"] = config.webhooks
    if config.emails is not None:
        user_config["emails"] = config.emails
    return user_config

@router.get("/admin")
async def get_admin_config():
    return admin_config

@router.post("/admin")
async def update_admin_config(config: AdminConfigUpdate):
    if config.whisper_model:
        admin_config["whisper_model"] = config.whisper_model
    if config.ollama_model:
        admin_config["ollama_model"] = config.ollama_model
    return admin_config
