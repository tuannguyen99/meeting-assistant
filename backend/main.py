from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Meeting Assistant API", version="0.1.0")

# CORS Configuration
origins = [
    "http://localhost:3000",  # Frontend
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from api.endpoints import config, recording, minutes

app.include_router(config.router, prefix="/api/config", tags=["config"])
app.include_router(recording.router, prefix="/api/recording", tags=["recording"])
app.include_router(minutes.router, prefix="/api/minutes", tags=["minutes"])

@app.get("/")
async def root():
    return {"message": "Meeting Assistant API is running"}
