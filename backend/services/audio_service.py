import os
from pydub import AudioSegment

class AudioService:
    def get_audio_duration(self, file_path: str) -> float:
        try:
            audio = AudioSegment.from_file(file_path)
            return len(audio) / 1000.0
        except Exception:
            return 0.0

    def convert_to_wav(self, file_path: str) -> str:
        # Implementation to ensure audio is in correct format for Whisper
        # For now, just return path assuming it's compatible or handled by WhisperX
        return file_path
