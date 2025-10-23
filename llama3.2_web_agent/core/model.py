import requests
from config.settings import OLLAMA_MODEL

class OllamaClient:
    def __init__(self, base_url="http://localhost:11434/api"):
        self.base_url = base_url

    def generate(self, prompt, max_tokens=512):
        payload = {"model": OLLAMA_MODEL, "prompt": prompt, "stream": False, "options": {"num_predict": max_tokens}}
        r = requests.post(f"{self.base_url}/generate", json=payload)
        r.raise_for_status()
        return r.json().get("response", "")
