import whisperx
import torch
import gc

class TranscriptionService:
    def __init__(self, model_size="tiny", device="cpu", compute_type="int8"):
        self.model_size = model_size
        self.device = device
        self.compute_type = compute_type
        self.model = None
        self.diarize_model = None

    def _load_model(self):
        if self.model is None:
            print(f"Loading WhisperX model: {self.model_size} on {self.device}")
            self.model = whisperx.load_model(self.model_size, self.device, compute_type=self.compute_type)

    def transcribe(self, audio_path: str, batch_size=16):
        self._load_model()
        
        # 1. Transcribe
        print(f"Transcribing {audio_path}...")
        audio = whisperx.load_audio(audio_path)
        result = self.model.transcribe(audio, batch_size=batch_size)
        
        # 2. Align (Optional but recommended for better timestamps)
        # model_a, metadata = whisperx.load_align_model(language_code=result["language"], device=self.device)
        # result = whisperx.align(result["segments"], model_a, metadata, audio, self.device, return_char_alignments=False)
        
        # 3. Diarization (Optional - requires HuggingFace token)
        # For now, we'll skip diarization to avoid auth complexity in this step, 
        # but the structure allows adding it.
        
        # Format segments
        segments = []
        for segment in result["segments"]:
            segments.append({
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"].strip(),
                "speaker": segment.get("speaker", "Unknown") 
            })
            
        # Cleanup to free memory if needed (optional)
        # gc.collect()
        # torch.cuda.empty_cache()
        
        return {
            "segments": segments,
            "language": result["language"]
        }
