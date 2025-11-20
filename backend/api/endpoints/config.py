from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict
from config import get_app_config, get_device, get_compute_type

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
    "ollama_model": "llama3.2:1b",
    "use_gpu": True,  # Enable GPU if available
    "force_cpu": False  # Force CPU mode even if GPU is available
}

class UserConfigUpdate(BaseModel):
    prompts: Optional[Dict[str, str]] = None
    webhooks: Optional[list[str]] = None
    emails: Optional[list[str]] = None

class AdminConfigUpdate(BaseModel):
    whisper_model: Optional[str] = None
    ollama_model: Optional[str] = None
    use_gpu: Optional[bool] = None
    force_cpu: Optional[bool] = None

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
    if config.use_gpu is not None:
        admin_config["use_gpu"] = config.use_gpu
    if config.force_cpu is not None:
        admin_config["force_cpu"] = config.force_cpu
        # Update app config when force_cpu changes
        app_config = get_app_config()
        app_config.update_device(force_cpu=config.force_cpu)
    return admin_config

@router.get("/gpu-status")
async def get_gpu_status():
    """Get GPU availability and configuration status."""
    app_config = get_app_config()
    return {
        "gpu_enabled": admin_config.get("use_gpu", True),
        "force_cpu": admin_config.get("force_cpu", False),
        "current_device": app_config.device,
        "compute_type": app_config.compute_type,
        "batch_size": app_config.batch_size,
        "gpu_info": app_config.gpu_info
    }
