import requests
import json

class LLMService:
    def __init__(self, model="llama3:8b", base_url="http://localhost:11434"):
        self.model = model
        self.base_url = base_url

    def summarize(self, text: str, prompt: str) -> str:
        full_prompt = f"{prompt}\n\nTranscript:\n{text}"
        
        try:
            print(f"Sending summarization request to Ollama ({self.model})...")
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": full_prompt,
                    "stream": False
                }
            )
            response.raise_for_status()
            return response.json()["response"]
        except Exception as e:
            print(f"Ollama Error: {e}")
            return f"Error generating summary: {str(e)}"
