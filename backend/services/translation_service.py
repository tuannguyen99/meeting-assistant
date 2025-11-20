import requests

class TranslationService:
    def __init__(self, model="llama3:8b", base_url="http://localhost:11434"):
        self.model = model
        self.base_url = base_url

    def translate(self, text: str, target_lang="Japanese") -> str:
        prompt = f"Translate the following meeting minutes into {target_lang}. Keep the formatting (markdown) exactly the same, just translate the content.\n\n{text}"
        
        try:
            print(f"Sending translation request to Ollama ({self.model})...")
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                }
            )
            response.raise_for_status()
            return response.json()["response"]
        except Exception as e:
            print(f"Translation Error: {e}")
            return f"Error translating: {str(e)}"
