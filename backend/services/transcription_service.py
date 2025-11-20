import whisperx
import torch
import gc
from config import get_device, get_compute_type, get_batch_size

class TranscriptionService:
    def __init__(self, model_size="tiny", device=None, compute_type=None, batch_size=None):
        """
        Initialize TranscriptionService with GPU support.
        
        Args:
            model_size: WhisperX model size (tiny, base, small, medium, large-v2, etc.)
            device: Device to use ('cuda' or 'cpu'). If None, auto-detects.
            compute_type: Compute type ('float16' for GPU, 'int8' for CPU). If None, auto-detects.
            batch_size: Batch size for transcription. If None, auto-detects based on device.
        """
        self.model_size = model_size
        self.device = device if device is not None else get_device()
        self.compute_type = compute_type if compute_type is not None else get_compute_type(self.device)
        self.default_batch_size = batch_size if batch_size is not None else get_batch_size(self.device)
        self.model = None
        self.diarize_model = None
        
        print(f"TranscriptionService initialized: model={model_size}, device={self.device}, compute_type={self.compute_type}")

    def _load_model(self):
        if self.model is None:
            print(f"Loading WhisperX model: {self.model_size} on {self.device} with {self.compute_type} precision")
            self.model = whisperx.load_model(self.model_size, self.device, compute_type=self.compute_type)
            print(f"WhisperX model loaded successfully on {self.device}")

    def transcribe(self, audio_path: str, batch_size=None):
        """
        Transcribe audio file using WhisperX.
        
        Args:
            audio_path: Path to audio file
            batch_size: Batch size for transcription. If None, uses default based on device.
            
        Returns:
            Dictionary with segments and language
        """
        self._load_model()
        
        if batch_size is None:
            batch_size = self.default_batch_size
        
        # 1. Transcribe
        print(f"Transcribing {audio_path} with batch_size={batch_size}...")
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
        
        # Cleanup to free GPU memory
        if self.device == "cuda":
            gc.collect()
            torch.cuda.empty_cache()
            print("GPU memory cleared")
        
        return {
            "segments": segments,
            "language": result["language"]
        }
